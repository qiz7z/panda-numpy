"""校验原始快照、Notebook 格式，并用真实 Jupyter 内核执行教学示例。

无参数执行所有参考答案和所有学生空白模板；通过不代表学生已填完 TODO。
--only NAME 可只运行一个 Notebook 文件（如 01_chipotle.ipynb，默认选择 solutions 版本）。
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
# 让运行时、缓存和配置留在项目中，不需要修改用户全局 Jupyter 配置。
cache = ROOT/'outputs/.runtime'
for name, sub in [('JUPYTER_RUNTIME_DIR','jupyter-runtime'), ('JUPYTER_CONFIG_DIR','jupyter-config'),
                  ('IPYTHONDIR','ipython'), ('MPLCONFIGDIR','matplotlib')]:
    folder = cache/sub
    folder.mkdir(parents=True, exist_ok=True)
    os.environ[name] = str(folder)
os.environ['MPLBACKEND'] = 'Agg'
os.environ['PYTHONIOENCODING'] = 'utf-8'

import nbformat
from nbclient import NotebookClient
from jupyter_client.kernelspec import KernelSpecManager


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--only', help='仅运行这个 Notebook 文件名')
    args = parser.parse_args()
    report = {'python': sys.executable, 'integrity': [], 'notebooks': []}
    manifest_path = ROOT/'data/raw/manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    for record in manifest:
        target = ROOT/'data/raw'/record['file']
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        if digest != record.get('sha256'):
            raise AssertionError(f'原始快照哈希不一致：{target.name}')
        report['integrity'].append(target.name)
    paths = sorted((ROOT/'notebooks').glob('*.ipynb')) + sorted((ROOT/'solutions').glob('*.ipynb'))
    if args.only:
        paths = [p for p in paths if p.name == args.only and (p.parent.name=='solutions' or p.name.startswith('00_'))]
        if not paths:
            raise ValueError('没有匹配的 Notebook')
    specs = KernelSpecManager().get_all_specs()
    if 'panda-numpy' not in specs:
        raise RuntimeError('请先注册 panda-numpy 内核，再运行校验')
    kernel_python = Path(specs['panda-numpy']['spec']['argv'][0]).resolve()
    if kernel_python != Path(sys.executable).resolve():
        raise RuntimeError(f'验证脚本和 Jupyter 内核不是同一个环境：{kernel_python}')
    for path in paths:
        print('RUN', path.relative_to(ROOT), flush=True)
        started = time.monotonic()
        notebook = nbformat.read(path, as_version=4)
        nbformat.validate(notebook)
        for index, cell in enumerate(notebook.cells):
            if cell.cell_type == 'code':
                compile(cell.source, f'{path.name}:cell{index}', 'exec')
        client = NotebookClient(notebook, timeout=90, kernel_name='panda-numpy',
                                resources={'metadata': {'path': str(ROOT)}})
        result = client.execute()
        errors = [output for cell in result.cells if cell.cell_type=='code'
                  for output in cell.get('outputs',[]) if output.output_type=='error']
        if errors:
            raise AssertionError(f'{path.name} 执行出现错误')
        destination = ROOT/'outputs/reference/executed'/path.parent.name/path.name
        destination.parent.mkdir(parents=True, exist_ok=True)
        nbformat.write(result, destination)
        code_cells = sum(cell.cell_type=='code' for cell in result.cells)
        record = {'path': str(path.relative_to(ROOT)), 'code_cells': code_cells,
                  'seconds': round(time.monotonic()-started,2), 'status':'passed'}
        report['notebooks'].append(record)
        print('PASS', path.name, record['seconds'], 'seconds', flush=True)
    target = ROOT/'outputs/verification.json'
    target.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'完成：{len(paths)} 个 Notebook 通过执行。空白练习通过表示模板可运行，不表示 TODO 已完成。', flush=True)


if __name__ == '__main__':
    main()
