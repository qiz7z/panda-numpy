# panda-numpy

This is a repository of learning pandas and numpy.

用于学习 NumPy 和 pandas 的练习仓库，包含基础练习、项目任务、参考解答和结果检查代码。

## 从这里开始

1. 阅读 [项目练习室说明](project-lab/README.md)。
2. 完成 [Jupyter 热身](project-lab/notebooks/00_jupyter_warmup.ipynb)。
3. 按顺序完成三个项目，先做练习版，再对照参考答案。
4. 需要复习基础知识时，查看 [四周学习路线](学习路线.md)。

| 项目 | 练习版 | 参考答案 | 主要内容 |
| --- | --- | --- | --- |
| Chipotle 点餐分析 | [01_chipotle.ipynb](project-lab/notebooks/01_chipotle.ipynb) | [答案](project-lab/solutions/01_chipotle.ipynb) | 金额清洗、分组汇总、商品排行、NumPy 分档 |
| 教师标签更新审计 | [02_tag_audit.ipynb](project-lab/notebooks/02_tag_audit.ipynb) | [答案](project-lab/solutions/02_tag_audit.ipynb) | 标签解析、差异统计、抽样审阅 |
| 自行车与天气分析 | [03_bikes_weather.ipynb](project-lab/notebooks/03_bikes_weather.ipynb) | [答案](project-lab/solutions/03_bikes_weather.ipynb) | 日期处理、多表连接、时间序列、NumPy 广播 |

## 数据与运行

- Python 依赖见 [requirements.txt](project-lab/requirements.txt)，环境和启动方法见项目练习室说明。
- 原始数据快照保留在本地。公开数据的下载地址和 SHA256 记录在 [manifest.json](project-lab/data/raw/manifest.json)；下载后放入 `project-lab/data/raw/`。
- 标签审计使用的 `external500_old_vs_new.csv` 为本地私人数据，需自行提供并放在仓库根目录。
- 运行输出、本机配置和 Notebook 缓存通过 `.gitignore` 保留在本地。

## 来源与许可

根目录保留创建仓库时的 MIT [LICENSE](LICENSE)。`project-lab` 教学材料及第三方内容的具体许可、署名和使用范围以 [SOURCES.md](project-lab/SOURCES.md) 及相应文件声明为准。
