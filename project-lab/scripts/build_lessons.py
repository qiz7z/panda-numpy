"""维护用：生成中文练习与独立参考答案。学习时从 notebooks 开始。"""
from pathlib import Path
import textwrap
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
for folder in ['notebooks', 'solutions', 'outputs', 'reports', 'src']:
    (ROOT / folder).mkdir(parents=True, exist_ok=True)


def md(text):
    return nbf.v4.new_markdown_cell(textwrap.dedent(text).strip())


def code(text):
    return nbf.v4.new_code_cell(textwrap.dedent(text).strip())


def bootstrap(project, solution=False):
    output = f'outputs/reference/{project}' if solution else f'outputs/{project}'
    return code(f'''
        from pathlib import Path
        import sys
        import sqlite3
        import numpy as np
        import pandas as pd
        import matplotlib.pyplot as plt
        from IPython.display import display

        # 从项目根目录或 notebooks / solutions 目录启动都能找到数据。
        current = Path.cwd().resolve()
        candidates = [current, *current.parents, current / 'project-lab']
        ROOT = next((p for p in candidates if (p/'src/checks.py').exists()), None)
        if ROOT is None:
            raise FileNotFoundError('请从 project-lab 目录启动 JupyterLab')
        if str(ROOT) not in sys.path:
            sys.path.insert(0, str(ROOT))
        from src.checks import (check_chipotle, check_orders, check_products,
                                check_tag_features, check_tag_long,
                                check_bikes, check_weather, check_join)
        DATA = ROOT / 'data/raw'
        OUT = ROOT / '{output}'
        OUT.mkdir(parents=True, exist_ok=True)
        print('Python:', sys.executable)
        print('pandas:', pd.__version__, 'NumPy:', np.__version__)
        print('项目目录:', ROOT)
    ''')


def add_task(cells, title, prompt, variables, starter, answer, checks, hint, solution):
    cells.append(md(f'## {title}\n\n{prompt}\n\n<details><summary>卡住时展开提示</summary>\n\n{hint}\n\n</details>'))
    cells.append(code(answer if solution else starter))
    condition = ' and '.join(f'{name} is not None' for name in variables)
    cells.append(code(f"if {condition}:\n{textwrap.indent(textwrap.dedent(checks).strip(), '    ')}\nelse:\n    print('待完成：请填写上一格的 TODO，再运行这一格自测。')"))


def save(name, cells, solution=False):
    nb = nbf.v4.new_notebook(cells=cells)
    nb.metadata.kernelspec = {'display_name': 'Python (panda-numpy)', 'language': 'python', 'name': 'panda-numpy'}
    nb.metadata.language_info = {'name': 'python', 'version': '3.12'}
    folder = 'solutions' if solution else 'notebooks'
    target = ROOT / folder / name
    if target.exists():
        raise FileExistsError(f'拒绝覆盖已有课程：{target}')
    nbf.validate(nb)
    nbf.write(nb, target)


warmup = [md('''
# 00 · 先完成一次从打开到运行的闭环

用时约 20–30 分钟。目标：会运行单元格、区分代码与 Markdown、确认内核、读数据和画图。

1. 打开项目根目录的 `start_jupyter.cmd`，进入本 Notebook。
2. 右上角选择 **Python (panda-numpy)**。
3. 点中单元格，按 **Shift+Enter** 运行；输出出现在下方。
4. 每次做完一节，使用菜单 **Kernel → Restart Kernel and Run All Cells**，检查能否从头重跑。
5. 练习文件中的 `None` 表示“等你填写的答案”，不是需要安装的包。自测显示“待完成”时，回到上一格填代码。

如果从未写过 Python，先读下面的微型例子：变量保存结果；列表保存多个值；函数把一段逻辑命名后重复使用。完整 Python 基础可按需补，不用等全部学完才做项目。
'''), bootstrap('00_warmup'), code('''
# 三个订单金额只是用于热身的虚构小例子，不是项目原始数据。
amounts = np.array([12.5, 20.0, 8.0])
print('数组形状:', amounts.shape, '类型:', amounts.dtype)
print('平均值:', amounts.mean())
print('大于 10 的金额:', amounts[amounts > 10])

def add_fee(amount, fee=1.0):
    return amount + fee

print('函数用于整个数组:', add_fee(amounts))
# 自己改：把筛选阈值改成 15，先猜结果再运行。
'''), code('''
# DataFrame = 有列名和行索引的二维表；Series = 其中的一列。
demo = pd.DataFrame({'order_id': [1, 1, 2], 'amount': [5.0, 7.0, 10.0]})
display(demo)
display(demo.groupby('order_id')['amount'].sum())
# 思考：为什么三行明细，只有两个订单？
'''), code('''
# 同一数据可以用 NumPy 的二维数组表示；axis=0 沿行向下汇总各列。
matrix = np.array([[1, 2], [3, 4], [5, 6]])
print('shape:', matrix.shape, 'axis=0:', matrix.sum(axis=0), 'axis=1:', matrix.sum(axis=1))
assert np.array_equal(matrix.sum(axis=0), [9, 12])
'''), code('''
# 读一次真实文件。每行是订单商品明细，不是一个人。
chipotle = pd.read_csv(DATA/'chipotle.tsv', sep='\t')
display(chipotle.head())
print('行数、列数:', chipotle.shape)
assert chipotle.shape == (4622, 5)
'''), code('''
# 画一个可编辑的 Matplotlib 图。课程图中使用英文标签，避开字体环境差异。
fig, ax = plt.subplots(figsize=(6, 3))
ax.bar(['A', 'B', 'C'], amounts)
ax.set(title='Example order amounts', ylabel='USD')
fig.tight_layout()
fig.savefig(OUT/'first_chart.png', dpi=140)
plt.show()
'''), md('''
## 完成标准

- 能解释三行明细与两个订单的差别。
- 能把筛选阈值改成 15 并解释结果。
- 能看到真实数据和图，且输出的 Python 路径属于 panda-numpy 环境。
- 从干净内核全部运行一次没有报错后，打开 `01_chipotle.ipynb`。

遇到 `ModuleNotFoundError` 先核对内核；遇到 `NameError` 先运行上面的格子；遇到自测 `AssertionError`，读错误文字并回看统计口径。
''')]
save('00_jupyter_warmup.ipynb', warmup)


for solution in [False, True]:
    c = [md('''
# 01 · 给一家餐饮店做订单经营分析

你是分析员，要交付“订单金额与畅销商品简报”。分 2 次，每次 45–60 分钟完成。

需要回答：有多少订单、卖出多少件、记录金额合计多少、哪些商品最畅销、平均每单金额如何？

本项目使用开源练习常用的 Chipotle 教学数据快照。没有顾客 ID、日期、成本和税费，不能据此分析复购、月增长或利润。原始出处见项目 `SOURCES.md`。

**业务规则**：`item_price` 按明细行金额理解。数量为 2 的 Chicken Bowl 记为 $16.98，平均每件 $8.49；不要把行金额再乘一次数量。外观完全相同的行也可能是重复点单，未经业务依据不删除。

每道题先写代码，再运行下面的自测。完成后可以对照 solutions 中的同名 Notebook。
'''), bootstrap('01_chipotle', solution), code('''
raw = pd.read_csv(DATA/'chipotle.tsv', sep='\t')
display(raw.head())
display(raw.loc[raw['quantity'].gt(1)].head(3))
raw.info()
''')]
    add_task(c, '任务 1 · 先体检，再计算', '''生成 `profile` 字典，键为 `rows`、`columns`、`orders`、`units`、`duplicate_rows`；分别计算明细行数、列数、订单数、件数、完全重复的行数。再查看每列缺失数量。''', ['profile'], '''# TODO：把 None 替换为你计算的字典。
profile = None
''', '''profile = {
    'rows': len(raw), 'columns': raw.shape[1],
    'orders': raw['order_id'].nunique(), 'units': int(raw['quantity'].sum()),
    'duplicate_rows': int(raw.duplicated().sum()),
}
display(profile)
display(raw.isna().sum())''', '''assert profile == {'rows': 4622, 'columns': 5, 'orders': 1834, 'units': 4972, 'duplicate_rows': 59}
print('通过：已区分明细、订单、件数，并识别重复外观')''', '`len`、`shape`、`nunique`、`sum`、`duplicated`；有重复不等于应该删。', solution)
    add_task(c, '任务 2 · 金额清洗与单价', '''创建 `clean = raw.copy()`，新增 `line_cents`（整数美分，来自 `item_price`），新增 `unit_usd`（行金额÷件数，单位美元）。保留全部明细和原字段。金额转换失败应报错，不要静默填零。''', ['clean'], '''clean = None  # TODO：复制原表，再添加两个字段。''', '''clean = raw.copy()
line_usd = pd.to_numeric(clean['item_price'].str.strip().str.replace('$', '', regex=False), errors='raise')
clean['line_cents'] = (line_usd * 100).round().astype('int64')
clean['unit_usd'] = clean['line_cents'] / 100 / clean['quantity']
display(clean.head())''', 'check_chipotle(clean)', '先用 `.str.strip()` 和 `.str.replace("$", "", regex=False)`，再 `pd.to_numeric`；整数美分方便精确对账。', solution)
    add_task(c, '任务 3 · 从明细得到订单表', '''生成以 `order_id` 为索引的 `orders`，三列是 `amount_cents`、`units`、`lines`。再生成 `metrics` 字典，键是 `total_usd`、`mean_order_usd`、`median_order_usd`。注意平均每行金额不是平均每单金额。''', ['clean', 'orders', 'metrics'], '''orders = None
metrics = None''', '''orders = clean.groupby('order_id').agg(
    amount_cents=('line_cents', 'sum'), units=('quantity', 'sum'), lines=('quantity', 'size')
)
metrics = {
    'total_usd': float(orders['amount_cents'].sum()/100),
    'mean_order_usd': float(orders['amount_cents'].mean()/100),
    'median_order_usd': float(orders['amount_cents'].median()/100),
}
display(orders.head())
display(metrics)''', '''check_orders(orders, clean)
assert np.isclose(metrics['total_usd'], 34500.16)
assert np.isclose(metrics['mean_order_usd'], orders['amount_cents'].mean()/100)
assert np.isclose(metrics['median_order_usd'], orders['amount_cents'].median()/100)
print('通过：平均每单金额的分母是订单数')''', '`groupby(...).agg(新列名=(原列名, 聚合函数))`；`size` 数明细行，`sum` 加件数或金额。', solution)
    add_task(c, '任务 4 · 销量榜与金额榜', '''生成 `products` 商品汇总表，以 `item_name` 为索引，列为 `units`、`amount_cents`。展示按销量前 10 与按金额前 10 的商品，并解释排名为什么可能不同。''', ['clean', 'products'], 'products = None', '''products = clean.groupby('item_name').agg(units=('quantity', 'sum'), amount_cents=('line_cents', 'sum'))
display(products.nlargest(10, 'units'))
display(products.nlargest(10, 'amount_cents'))''', 'check_products(products, clean)', '`groupby` 后用 `nlargest`；销量不能用每个商品出现的明细行数代替。', solution)
    add_task(c, '任务 5 · 用 NumPy 批量分档', '''用 `np.select` 生成与 `orders` 等长的一维数组 `bands`。订单金额小于 $15 为 `small`，$15 至不足 $30 为 `medium`，$30 及以上为 `large`。禁止逐行 for 循环；展示各档订单数。''', ['orders', 'bands'], 'bands = None', '''amount = orders['amount_cents'].to_numpy()
bands = np.select([amount < 1500, amount < 3000], ['small', 'medium'], default='large')
display(pd.Series(bands).value_counts())''', '''expected = np.where(orders['amount_cents'] < 1500, 'small', np.where(orders['amount_cents'] < 3000, 'medium', 'large'))
assert isinstance(bands, np.ndarray) and bands.ndim == 1
assert np.array_equal(bands, expected)
print('通过：边界与向量化分档正确')''', '`np.select` 按条件顺序匹配，第一项满足后不再尝试下一项；美分阈值是 1500 和 3000。', solution)
    add_task(c, '任务 6 · 交付图表与 SQL 复核', '''将商品销量前 10 画成水平条形图，保存 `top_items.png`；订单表保存为 `orders.csv`。再用 `sqlite3` 把 clean 写入本地 `orders.sqlite` 的 `order_lines` 表，用 SQL 按商品汇总，结果命名为 `sql_products`（索引和两列与 products 相同）。重复运行时替换该练习表。''', ['clean', 'orders', 'products', 'sql_products'], '''sql_products = None
# TODO：画图、导出 CSV，再用 with sqlite3.connect(...) 做 SQL 复核。''', '''top = products.nlargest(10, 'units').sort_values('units')
fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(top.index, top['units'], color='#2b7a78')
ax.set(xlabel='Units sold', title='Top 10 items by units')
fig.tight_layout()
fig.savefig(OUT/'top_items.png', dpi=140)
plt.show()
orders.to_csv(OUT/'orders.csv', encoding='utf-8-sig')
with sqlite3.connect(OUT/'orders.sqlite') as connection:
    clean.to_sql('order_lines', connection, if_exists='replace', index=False)
    sql_products = pd.read_sql_query(
        'SELECT item_name, SUM(quantity) AS units, SUM(line_cents) AS amount_cents FROM order_lines GROUP BY item_name',
        connection, index_col='item_name'
    )
display(sql_products.head())''', '''pd.testing.assert_frame_equal(sql_products.sort_index(), products.sort_index(), check_dtype=False)
assert (OUT/'top_items.png').exists() and (OUT/'orders.csv').exists()
print('通过：图表、CSV 与 SQL 交叉验证完成')''', '`barh` 适合长商品名；`to_sql`、`read_sql_query`；SQL 中也不要把行金额再乘数量。', solution)
    c.append(md('''
## 写报告与自主加餐

把 `reports/report_template.md` 复制为你的报告，写三条带数字、单位和口径的发现，再写两条数据限制。

自主加餐：写函数 `summarize_orders(frame)`，传入 clean 返回 orders；用两个手工订单检验函数。然后用 Git 查看 diff 并做自己的第一次提交（课程不会自动初始化 Git 或发布内容）。

完成标准：六项自测通过、报告写完、重启内核从头运行无错。产物在 `outputs/01_chipotle`，参考答案产物在 `outputs/reference/01_chipotle`。
'''))
    save('01_chipotle.ipynb', c, solution)

    c = [md('''
# 02 · 给标签更新做一次可复核的数据审计

分 3 次，每次 45–60 分钟。使用你现有的 500 条记录，回答：新旧标签如何变化？变化是否与已有评审记录一致？哪些样本值得复核？

学习字符串处理、集合、缺失值、`explode`、交叉表、固定随机种子和人工抽样。

**先定规则**：教师 ID 作为字符串读取；按中文分号 `；` 拆标签、去空白、同一教师内去重。原始缺失不等于明确没有标签。任意一侧缺失时，比较指标记为未知；两边都明确为空时 Jaccard 也记未知。本练习不合并同义词。

字段名可能误导：本文件 `standard_department_name` 实际存放学校，`std_name` 存放学院/院系；分析前应看值再命名。`judge_final_verdict` 的生成方式未核实，只叫“已有评审记录”，不默认它是人工真值。标签多或相似度高都不等于质量好。
'''), bootstrap('02_tag_audit', solution), code('''
source_path = ROOT.parent/'external500_old_vs_new.csv'
source = pd.read_csv(source_path, dtype={'t_id': 'string'}, encoding='utf-8')
print('数据形状:', source.shape, 'ID 是否唯一:', source['t_id'].is_unique)
display(source[['tags', 'new_tags_exp18']].isna().sum())
display(source['judge_final_verdict'].value_counts(dropna=False))
assert source.shape == (500, 12)
assert source['t_id'].notna().all() and source['t_id'].is_unique
''')]
    add_task(c, '任务 1 · 写安全的标签解析函数', '''实现 `parse_tags(value)`：缺失返回 None，明确空字符串返回空集合，其余按中文分号切开、去空白和去重。不使用 eval。''', ['parse_tags'], '''parse_tags = None  # TODO：替换为 def parse_tags(value): ...''', '''def parse_tags(value):
    if pd.isna(value):
        return None
    return {part.strip() for part in str(value).split('；') if part.strip()}''', '''assert parse_tags(pd.NA) is None
assert parse_tags('') == set()
assert parse_tags(' 人工智能；数学；人工智能； ') == {'人工智能', '数学'}
print('通过：缺失、空集合、重复和空白均已处理')''', '`pd.isna(value)`；集合推导式；缺失和空字符串走不同分支。', solution)
    add_task(c, '任务 2 · 计算变化特征', '''定义函数 `compare_tags(old, new)`，接受解析后的两个集合或 None，返回 Series，字段为 `old_count,new_count,added_count,removed_count,common_count,jaccard`。存在缺失时六项均记 np.nan；Jaccard=交集大小÷并集大小，空并集记 np.nan。生成 `features`，保留 source 的行顺序和 t_id。''', ['parse_tags', 'compare_tags', 'features'], '''compare_tags = None
features = None''', '''def compare_tags(old, new):
    names = ['old_count', 'new_count', 'added_count', 'removed_count', 'common_count', 'jaccard']
    if old is None or new is None:
        return pd.Series(dict.fromkeys(names, np.nan))
    union = old | new
    values = [len(old), len(new), len(new-old), len(old-new), len(old&new),
              len(old&new)/len(union) if union else np.nan]
    return pd.Series(dict(zip(names, values)))

parsed = source[['tags', 'new_tags_exp18']].map(parse_tags)
comparisons = parsed.apply(lambda row: compare_tags(row['tags'], row['new_tags_exp18']), axis=1)
features = pd.concat([source[['t_id']].copy(), comparisons], axis=1)
display(features.head())''', '''check_tag_features(features, source)
assert compare_tags(None, {'数学'}).isna().all()
assert pd.isna(compare_tags(set(), set())['jaccard'])
assert compare_tags({'A','B'}, {'B','C'})['added_count'] == 1
print('通过：函数也通过了边界样例')''', '`new-old` 是新增，`old-new` 是删除；此处集合运算采用清晰的逐行函数是合理的，数值分档再用 NumPy。', solution)
    add_task(c, '任务 3 · 按评审记录汇总', '''将 source 的评审列与 features 按 t_id 一对一连接为 `audit`，用 `validate='one_to_one'`。按评审结论生成 `summary`，列为 `records`、`comparable`（非缺失 jaccard 数量）、`mean_added`、`mean_removed`、`mean_jaccard`。同时展示样本量。''', ['features', 'audit', 'summary'], '''audit = None
summary = None''', '''audit = source[['t_id', 'judge_final_verdict']].merge(features, on='t_id', how='left', validate='one_to_one')
summary = audit.groupby('judge_final_verdict', dropna=False).agg(
    records=('t_id', 'size'), comparable=('jaccard', 'count'),
    mean_added=('added_count', 'mean'), mean_removed=('removed_count', 'mean'), mean_jaccard=('jaccard', 'mean')
)
display(summary)''', '''assert len(audit) == len(source) and audit['t_id'].is_unique
assert summary['records'].sum() == 500
assert summary['comparable'].sum() == features['jaccard'].notna().sum()
for verdict, group in audit.groupby('judge_final_verdict'):
    row = summary.loc[verdict]
    assert np.isclose(row['mean_added'], group['added_count'].mean())
    assert np.isclose(row['mean_removed'], group['removed_count'].mean())
    assert np.isclose(row['mean_jaccard'], group['jaccard'].mean())
print('通过：连接和各组统计对账一致')''', '`size` 包含缺失行，`count` 排除缺失；不要用“可比较样本”分母冒充全部样本。', solution)
    add_task(c, '任务 4 · 标签长表与频数', '''生成 `tag_long`，仅保留 `t_id,tag` 两列，每位教师每个有效新标签一行，缺失和空标签不进入长表。再计算出现教师数前 15 的标签。''', ['parse_tags', 'tag_long'], 'tag_long = None', '''tag_long = source[['t_id']].assign(tag=source['new_tags_exp18'].map(parse_tags))
# 排序确保集合展开顺序可重复；不是把 None 当成空标签用于比较。
tag_long['tag'] = tag_long['tag'].map(lambda value: sorted(value) if value is not None else [])
tag_long = tag_long.explode('tag').dropna(subset=['tag']).reset_index(drop=True)
display(tag_long['tag'].value_counts().head(15))''', 'check_tag_long(tag_long, source)', '`assign` → `explode` → `dropna`；集合先转成排序列表，避免顺序不稳定。', solution)
    add_task(c, '任务 5 · 固定种子的分层抽样', '''按 `judge_final_verdict` 每组抽 2 条，少于 2 条则全取，使用 random_state=42。输出 `review_sample` 两列 t_id 和评审结论，按 t_id 排序。不要只抽变化最大的记录来代表全部。抽完再按 ID 回原表阅读材料，自行评价证据是否支持标签。''', ['review_sample'], 'review_sample = None', '''review_sample = pd.concat([
    group.sample(n=min(2, len(group)), random_state=42)
    for _, group in source.groupby('judge_final_verdict', dropna=False, sort=True)
])[['t_id', 'judge_final_verdict']].sort_values('t_id').reset_index(drop=True)
display(review_sample)
# 阅读材料时再运行：source.loc[source['t_id'].isin(review_sample['t_id']), ['t_id','text','tags','new_tags_exp18']]''', '''expected = pd.concat([g.sample(n=min(2,len(g)), random_state=42) for _,g in source.groupby('judge_final_verdict', dropna=False, sort=True)])
assert set(review_sample['t_id']) == set(expected['t_id'])
assert review_sample['t_id'].is_unique
print('通过：分层、样本数和随机种子可复现；抽样不代表全量质量结论')''', '每组 `sample` 后 `pd.concat`；固定种子便于复查，不会自动消除抽样偏差。', solution)
    add_task(c, '任务 6 · 导出可以复核的审计包', '''导出三个 CSV：tag_features.csv（features）、verdict_summary.csv（summary）、review_sample.csv（样本 ID 与评审记录）。不要把完整教师介绍和联系方式放入报告。将一个带有理由的人工复核结论写入 reports 下自己的报告。''', ['features', 'summary', 'review_sample', 'exported'], 'exported = None', '''features.to_csv(OUT/'tag_features.csv', index=False, encoding='utf-8-sig')
summary.to_csv(OUT/'verdict_summary.csv', encoding='utf-8-sig')
review_sample.to_csv(OUT/'review_sample.csv', index=False, encoding='utf-8-sig')
exported = True''', '''assert exported is True
for filename in ['tag_features.csv', 'verdict_summary.csv', 'review_sample.csv']:
    assert (OUT/filename).exists(), f'尚未保存 {filename}'
print('通过：审计导出完成。文字结论仍需你自己完成。')''', '`to_csv(..., encoding="utf-8-sig")` 便于 Windows 表格软件识别中文。', solution)
    c.append(md('''
## 结论边界与下一步

解释“新增更多”与“质量更好”的区别。举一个你实际阅读的样本，列出支持和不支持标签的材料。

自主加餐：按学校/院系汇总时，先分别展示 `standard_department_name`、`std_name` 的实际值；加上样本量，设最小样本门槛。不要把学校列误当成院系。

本地用户数据没有被赋予开源许可；分享练习仓库前排除原始用户 CSV、审计输出、执行过的 Notebook 和人工报告。`.gitignore` 是辅助，不能替代提交前检查。
'''))
    save('02_tag_audit.ipynb', c, solution)

    c = [md('''
# 03 · 自行车通行与天气：完成一次多表分析

分 3 次，每次 45–60 分钟。角色：城市出行分析员。回答：通行量怎样随日期变化？周末与工作日怎样比较？气温与计数有什么关系？

学习非 UTF-8 文件、日期格式、缺测、`resample`、`rolling`、`join`、矩阵广播和散点图。原始快照来自 pandas-cookbook，见 `SOURCES.md`。

**业务规则**：自行车列是计数器记录的通行次数，不是独立人数；只分析 `Berri 1`，避免跨站点重复计数。两列全缺失不是零。自行车文件覆盖 2012-01-01 至 2012-11-05，不是全年。天气是小时级，必须先变成日级再连接，日期按原数据的本地记录解释，不另作时区推断。
'''), bootstrap('03_bikes_weather', solution), code('''
bikes_raw = pd.read_csv(DATA/'bikes.csv', sep=';', encoding='latin1')
weather_raw = pd.read_csv(DATA/'weather_2012.csv', encoding='utf-8')
display(bikes_raw.head())
display(bikes_raw.isna().sum())
display(weather_raw.head())
print('自行车与天气形状:', bikes_raw.shape, weather_raw.shape)
''')]
    add_task(c, '任务 1 · 修正日期和粒度', '''创建 `bikes`：日期用 `%d/%m/%Y` 解析，索引名为 date，唯一数据列名为 rides，值来自 Berri 1；日期升序。检查重复日期、预期日期范围中的缺日和负数。不要给缺失值填零。''', ['bikes'], 'bikes = None', '''bikes = bikes_raw[['Date','Berri 1']].rename(columns={'Date':'date','Berri 1':'rides'})
bikes['date'] = pd.to_datetime(bikes['date'], format='%d/%m/%Y', errors='raise')
bikes = bikes.set_index('date').sort_index()
expected_dates = pd.date_range(bikes.index.min(), bikes.index.max(), freq='D')
print('日期范围:', bikes.index.min(), bikes.index.max())
print('缺日:', expected_dates.difference(bikes.index).tolist())
assert bikes['rides'].dropna().ge(0).all()''', 'check_bikes(bikes)', '`to_datetime(..., format=...)`；不要把 01/02/2012 猜成 1 月 2 日。', solution)
    add_task(c, '任务 2 · 把小时天气变为日天气', '''创建 `weather_daily`，日期索引名为 date，两列：temp_c（日均气温）与 hours（当天有效气温小时数）。使用 resample('D')。观察首末日期和 hours 分布，不能直接把小时温度当日均值。''', ['weather_daily'], 'weather_daily = None', '''weather = weather_raw.copy()
weather['date'] = pd.to_datetime(weather['Date/Time'], format='%Y-%m-%d %H:%M:%S', errors='raise')
weather = weather.set_index('date').sort_index()
assert weather.index.is_unique
weather_daily = weather.resample('D').agg(temp_c=('Temp (C)', 'mean'), hours=('Temp (C)', 'count'))
display(weather_daily.head())
display(weather_daily['hours'].value_counts())''', 'check_weather(weather_daily)', '先 set_index 到 DatetimeIndex，再 resample；当前天气快照有 366 天，2012 是闰年。', solution)
    add_task(c, '任务 3 · 安全连接并构造 NumPy 特征', '''以 bikes 为左表按日期连接 weather_daily，结果命名 daily，使用 validate='one_to_one'；新增 is_weekend（星期六日为 True），新增 temp_band（气温 <0 为 freezing，0 至不足 15 为 cool，>=15 为 warm）。若气温缺失，分档必须为 unknown。''', ['bikes','weather_daily','daily'], 'daily = None', '''daily = bikes.join(weather_daily, how='left', validate='one_to_one')
daily['is_weekend'] = daily.index.dayofweek >= 5
conditions = [daily['temp_c'].isna(), daily['temp_c'] < 0, daily['temp_c'] < 15]
daily['temp_band'] = np.select(conditions, ['unknown','freezing','cool'], default='warm')
display(daily.head())''', '''check_join(daily, bikes, weather_daily)
assert np.array_equal(daily['is_weekend'], daily.index.dayofweek >= 5)
expected = np.select([daily['temp_c'].isna(), daily['temp_c'] < 0, daily['temp_c'] < 15], ['unknown','freezing','cool'], default='warm')
assert np.array_equal(daily['temp_band'], expected)
print('通过：日期特征和带缺失分支的数值分档正确')''', '日数据直接连小时数据会把行数放大；`join` 前先聚合，`validate` 用来防止意外多对多。', solution)
    add_task(c, '任务 4 · 月报和七日趋势', '''生成 `monthly`，按月末 resample('ME')，三列 rides_total（sum，全部缺失时仍缺失）、observed_days（count）、mean_daily（mean）。生成 `rolling7`，为 daily['rides'] 的 7 日后向滚动均值，min_periods=7。展示周末与工作日的有效天数及日均计数。''', ['daily','monthly','rolling7'], '''monthly = None
rolling7 = None''', '''monthly = pd.DataFrame({
    'rides_total': daily['rides'].resample('ME').sum(min_count=1),
    'observed_days': daily['rides'].resample('ME').count(),
    'mean_daily': daily['rides'].resample('ME').mean(),
})
rolling7 = daily['rides'].rolling('7D', min_periods=7).mean()
display(monthly)
display(daily.groupby('is_weekend')['rides'].agg(['count','mean']))''', '''assert monthly['rides_total'].sum() == daily['rides'].sum()
assert monthly['observed_days'].sum() == daily['rides'].count()
assert np.allclose(monthly['mean_daily'], monthly['rides_total']/monthly['observed_days'])
pd.testing.assert_series_equal(rolling7, daily['rides'].rolling('7D', min_periods=7).mean())
assert rolling7.iloc[:6].isna().all()
print('通过：月报对账正确，滚动窗口边界正确')''', '最后一个月只有 5 天；先比较有效天数，不能直接把不完整月总量低解释为出行下降。', solution)
    add_task(c, '任务 5 · 二维 NumPy 与广播', '''提取 rides 和 temp_c 两列为二维浮点数组，按列计算标准化 `(x-列均值)/列标准差`，结果命名 z；使用总体标准差 ddof=0，不用逐行循环。单位不同的数据为什么不能直接比较数值大小？''', ['daily','z'], 'z = None', '''matrix = daily[['rides','temp_c']].to_numpy(dtype=float)
means = np.nanmean(matrix, axis=0)
stds = np.nanstd(matrix, axis=0, ddof=0)
assert (stds > 0).all(), '常数列不能直接除以标准差'
z = (matrix - means) / stds
print('shape:', matrix.shape, 'mean shape:', means.shape)
print('标准化后每列均值:', np.nanmean(z, axis=0))
print('标准化后每列标准差:', np.nanstd(z, axis=0))''', '''matrix = daily[['rides','temp_c']].to_numpy(dtype=float)
expected = (matrix-np.nanmean(matrix, axis=0))/np.nanstd(matrix, axis=0)
assert isinstance(z, np.ndarray) and z.shape == (len(daily), 2)
assert np.allclose(z, expected, equal_nan=True)
print('通过：二维数组、axis=0 与广播正确；标准化不会证明因果关系')''', '两列形状 (310,2) 减去列均值形状 (2,)；NumPy 自动广播。', solution)
    add_task(c, '任务 6 · 图、表和有限结论', '''做两行子图：上图是日计数与七日均线，下图是气温-计数散点图，横纵坐标注明单位。保存 bike_weather.png 和 daily.csv。计算 `correlation` 为有效成对观测的 Pearson 相关系数，并写出至少两个混杂因素，不能直接说气温导致出行增加。''', ['daily','rolling7','correlation'], 'correlation = None', '''fig, axes = plt.subplots(2, 1, figsize=(10, 8))
axes[0].plot(daily.index, daily['rides'], alpha=0.35, label='Daily count')
axes[0].plot(daily.index, rolling7, color='#2b7a78', label='7-day mean')
axes[0].set(title='Berri 1 bicycle counter', ylabel='Passages / day')
axes[0].legend()
axes[1].scatter(daily['temp_c'], daily['rides'], s=16, alpha=0.5, color='#3a6ea5')
axes[1].set(xlabel='Daily mean temperature (C)', ylabel='Passages / day', title='Association, not a causal estimate')
fig.tight_layout()
fig.savefig(OUT/'bike_weather.png', dpi=140)
plt.show()
daily.to_csv(OUT/'daily.csv', encoding='utf-8-sig')
correlation = daily[['rides','temp_c']].corr().loc['rides','temp_c']
print('Pearson r:', correlation)''', '''expected = daily['rides'].corr(daily['temp_c'])
assert np.isclose(correlation, expected)
assert (OUT/'bike_weather.png').exists() and (OUT/'daily.csv').exists()
print('通过：图、表与相关系数已交付；因果解释需额外证据')''', '散点图先看形状再看相关系数；季节、工作日、降雨、节假日都可能影响观察结果。', solution)
    c.append(md('''
## 最终交付

使用报告模板，至少写清：覆盖时间、每行粒度、缺失规则、连接验证、三条发现、两条限制。

自主加餐（主线做完再选）：选第二个有效计数站，使用 `melt` 变成长表；把读取/清洗封装进函数；设计一个“日期重复会失败”的小样例检验。不要为了项目完整而急着引入机器学习或网页部署。

完成标准：六项自测通过，重启后从头重跑，并能口头解释“为什么要先聚合天气再连接”和“为什么最后一个月不能直接比较总量”。
'''))
    save('03_bikes_weather.ipynb', c, solution)

print('已生成 4 个练习 Notebook 与 3 个独立参考答案。')
