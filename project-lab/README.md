# pandas / NumPy 项目练习室

从真实数据出发，练习“提出问题 → 读入与清洗 → 分析与画图 → 自动检查 → 解释结论”。主线为三个项目：Chipotle 点餐、教师旧新标签审阅、Montreal 自行车与天气。重点是数据分析与工程习惯，不引入机器学习。

## 1. 开始前

- 项目目录：`C:\Users\10241\Desktop\panda-numpy\project-lab`。
- 专用环境：`D:\micromamba\envs\panda-numpy`，Python 3.12。
- 项目中的启动与验证命令使用该环境的 `python.exe`，不要求把它加入系统 PATH。
- 原始数据保留不改，分析与导出结果写入 `outputs/`。

在资源管理器双击项目根目录的 `start_jupyter.cmd`。它会使用专用环境运行 `Python -m jupyterlab`，并把 Notebook 根目录设为当前项目路径。保留启动终端；在浏览器中关闭页面不等于关闭 Jupyter 服务。

### 在 VS Code 中使用 Jupyter

1. 双击上一级目录的 [start_vscode.cmd](../start_vscode.cmd)，会在 VS Code 中打开整个练习目录和热身 Notebook。也可以在 VS Code 中使用“文件 → 打开文件夹”，打开上一级目录或当前 `project-lab` 目录。
2. Python、Pylance 和 Jupyter 官方扩展已安装；两级目录都配置了专用解释器 `D:\micromamba\envs\panda-numpy\python.exe`，`.ipynb` 默认由 Notebook 编辑器打开。
3. 在 Notebook 右上角的 **选择内核 / Select Kernel** 中选择 **Python (panda-numpy)**。若列表中没有，点 **选择其他内核 / Select Another Kernel → Python 环境 / Python Environments**，选择上述路径的解释器。若此文件夹以前选过其他解释器，可通过 `Ctrl+Shift+P → Python: Select Interpreter` 再选一次专用环境。
4. 选中代码单元格，按 **Shift+Enter** 运行；也可以点击 Notebook 上方的“全部运行 / Run All”。VS Code 会直接启动本地内核，无需先运行浏览器版 JupyterLab。
5. 上一级目录的 [Jupyter环境检查.ipynb](../Jupyter环境检查.ipynb) 提供解释器路径、pandas 表格与 Matplotlib 图的检查示例。第一格输出的 Python 路径应为上述专用环境。

如果 VS Code 提示工作区处于“受限模式 / Restricted Mode”，确认这是你自己的本地练习目录后，选择信任工作区，允许 Python 和 Jupyter 扩展运行。

### 在浏览器中使用 JupyterLab

也可以在 PowerShell 中运行：

```powershell
Set-Location 'C:\Users\10241\Desktop\panda-numpy\project-lab'
& 'D:\micromamba\envs\panda-numpy\python.exe' -m jupyterlab --notebook-dir 'C:\Users\10241\Desktop\panda-numpy\project-lab'
```

打开热身 Notebook 后，先检查 `sys.executable` 是否指向上述专用环境。Notebook 的当前工作目录不一定是项目根目录，按开头的 `Path` 定位单元格确认路径，不要靠反复修改工作目录解决问题。

## 2. 文件结构与阅读顺序

```text
project-lab/
├─ README.md
├─ SOURCES.md
├─ start_jupyter.cmd
├─ notebooks/
│  ├─ 00_jupyter_warmup.ipynb
│  ├─ 01_chipotle.ipynb
│  ├─ 02_tag_audit.ipynb
│  └─ 03_bikes_weather.ipynb
├─ solutions/
│  ├─ 01_chipotle.ipynb
│  ├─ 02_tag_audit.ipynb
│  └─ 03_bikes_weather.ipynb
├─ src/
│  └─ checks.py
├─ scripts/
│  └─ verify_project.py
├─ data/raw/
│  ├─ chipotle.tsv
│  ├─ bikes.csv
│  ├─ weather_2012.csv
│  ├─ manifest.json
│  ├─ pandas_exercises_LICENSE.txt
│  └─ pandas_cookbook_README.md
├─ outputs/
│  └─ reference/
└─ reports/
   └─ report_template.md
```

教师原始 CSV 位于项目的上一级：`../external500_old_vs_new.csv`。直接从该路径读取，不复制到项目、不公开原始内容。它不是 `data/raw/` 中的公共教学数据。

按 `00 → 01 → 02 → 03` 学习：

1. `00_jupyter_warmup.ipynb` 是完整可运行的热身，练习单元格、变量、运行顺序、错误信息与路径。
2. `01` 至 `03` 都包含任务提示与自测；对应参考答案在 `solutions/` 的同名 Notebook。
3. 先做学生版，先写下自己的思路，再按题查看参考答案。参考答案是一种实现，不要求逐字一致。
4. `src/checks.py` 仅放验收函数；它不替你完成分析。`outputs/reference/` 是验证参考结果区，不是学生提交区，不要把复制参考输出当作完成任务。

## 3. 如何做题与自测

练习代码中的 `None` 表示“这里由你填写”。例如 `order_summary = None` 需要替换为你算出的结果或生成结果的表达式。不要把题目占位的 `None` 和原始数据中的真实缺失值混为一谈。

未填写时，条件自测会提示“待完成”并暂时跳过该项验收，不因此阻断学习；**待完成不等于通过**。填写后重新运行计算单元格与对应自测。若后面的题依赖前面的结果，先完成前题。

一次练习的步骤：

1. 读问题，先说明一行数据、一个指标和分母分别代表什么。
2. 查看 `head()`、`shape`、`dtypes` 与缺失情况，再写计算。
3. 用几行小样本或手算核对，再看自测结果。
4. 自测失败时，先读错误中的实际值、预期条件和变量类型，尽量修正最小范围。
5. 用 Matplotlib 画必要的图，标清标题、坐标轴、单位与时间范围。
6. 最后执行 **Restart Kernel and Run All（重启内核并运行全部单元格）**，确认结果不依赖之前残留的变量或乱序执行。

在项目根目录也可以运行项目验证脚本：

```powershell
& 'D:\micromamba\envs\panda-numpy\python.exe' .\scripts\verify_project.py
```

项目验证、Notebook 自测和人工报告审阅各有作用。脚本能检查数据与计算约束，不能单独证明业务解释正确，也不等于所有学生题目已经完成。

## 4. 三个项目要回答什么

### 项目一：Chipotle 点餐

数据快照：`data/raw/chipotle.tsv`，4,622 行、5 列；使用 TSV 分隔符读取，清洗前先核对文件结构。

业务问题：

1. 有多少明细行、订单、商品种类和商品件数？它们为什么不同？
2. `item_price` 在这份数据中表示行金额还是单价？多件商品的记录能提供什么证据？
3. 记录金额合计、平均每单金额和订单金额中位数分别是多少？
4. 按商品件数和按金额排序，热门商品是否相同？
5. 哪些订单金额高？主要由购买数量还是平均每件金额解释？

用到：`read_csv`、字符串与数值转换、布尔筛选、`groupby`、`agg`、排序、NumPy 条件运算、Matplotlib。

自查：数量与金额解析失败可追踪；按订单和按商品汇总的金额分别能对回明细；商品销量之和等于总件数；浮点金额比较使用合适容差。

口径：明细行数不等于订单数、商品件数或人数。先确认价格含义，不能未经核验就把金额再次乘数量。记录金额不是利润；缺少成本、税费和退款口径时，不宣称净收入。

### 项目二：教师旧新标签审阅

输入：上一级 `external500_old_vs_new.csv`，约定快照为 500 行、12 列。字段包括 `t_id`、`name`、`standard_department_name`、`std_name`、`intro_len`、`tags`、`new_tags_exp18`、`input_mode`、`intro_head`、`text`、`judge_final_verdict`、`judge_final_reason`。读取后再核对实际字段与类型；ID 按标识符处理。

业务问题：

1. 教师 ID 是否唯一？标签缺失、格式错误与真正的空标签分别有多少？
2. 每位教师的新旧标签数量如何变化？哪些记录的变化最大？
3. 新增、删除与保留的标签分别是什么？新旧集合重叠多少？
4. 不同部门的变化有何差别？样本量和旧标签基数是否影响比较？
5. 固定规则抽样阅读教师资料后，新标签是否更准确、具体且有依据？

用到：数据类型、缺失处理、按实际格式解析标签、列表与集合、`explode`、分组统计、固定随机种子的抽样、函数与错误记录。

自查：清洗前后行数能对账；解析错误不被悄悄当作空标签；标签标准化后无空白项和重复项；逐行满足“新标签数 = 旧标签数 + 新增数 − 删除数”；连接表格不意外增加行数。

口径：标签多不等于质量好，变化大不等于改善大。缺失、解析失败与确实没有标签要分开。集合相似度不代表语义正确性；新旧都为空时单列说明。`judge_final_*` 的生成与审核方式未核实时，不把它默认当作独立人工真值。比较部门必须同时报告样本量。报告与公开结果以汇总为主，不复制原始教师资料。

### 项目三：Montreal 自行车与天气

数据快照：`bikes.csv` 为 310 行、10 列；`weather_2012.csv` 为 8,784 行、8 列。自行车文件的日期范围应在解析后检查，预期从 2012 年 1 月 1 日至 11 月 5 日，以实际数据为准，不能当作完整全年。天气为小时记录，要先汇总到日级再连接。

业务问题：

1. 自行车与天气各覆盖哪些时间？有没有重复日期、重复小时、缺日或缺测站点？
2. 选择一个明确的计数站点，它的每日计数与 7 日滚动均值有什么变化？
3. 工作日与周末的平均每日计数是否不同？各自有多少有效观测日？
4. 不同月份的日均计数如何变化？总量差异是否受到观测天数影响？
5. 将小时气温汇总为日均值后，与自行车计数怎样连接？观察到的相关关系有什么限制？

用到：日期解析、索引、`resample`、`rolling`、`merge`、Matplotlib；从小时到日级的聚合口径与连接键检查。

自查：日期解析失败可追踪；日级表键唯一且排序正确；缺日保留为缺测；连接前后主表行数可对账，日级连接可用 `validate="one_to_one"` 检查；只在双方有效观测日计算关联指标，并报告参与天数。

口径：通行计数不等于独立骑车人数，多个站点相加可能重复记录同一趟骑行。缺测不是零。2012 年为闰年，但不能据此要求自行车文件有 366 天。小时气温先汇总到日级，同时检查每天有效小时数；不要直接把小时天气连接到日计数而复制记录。气温相关不等于因果，季节、星期与其他天气因素都可能共同变化。

## 5. 八次课安排

建议每次 45–60 分钟：约 5 分钟回顾、10 分钟示范、25–35 分钟动手、最后 5–10 分钟自测和解释。

| 次数 | 主线任务 | 当次成果 | 顺带学习 |
| --- | --- | --- | --- |
| 1 | 完成 00 热身；开始 01 的读入与体检 | 能解释行、列、类型与路径 | Python 变量、错误信息、`Path`、环境与内核 |
| 2 | 完成 01 订单与商品分析 | 汇总表、图、三条有口径的结论 | pandas 分组、NumPy 条件运算、Matplotlib |
| 3 | 02 的字段核对、缺失与标签解析 | 数据契约、解析与异常记录 | 字符串、列表、集合、函数 |
| 4 | 02 的新增、删除、保留与部门汇总 | 标签变化表与自测 | `explode`、聚合、分母和样本量 |
| 5 | 02 的固定抽样与人工审阅 | 变化分析和质量判断分开的短报告 | 抽样复现、证据记录、评价规则 |
| 6 | 03 的日期、站点与自行车趋势 | 日期质量检查、趋势图 | 时间索引、滚动窗口、缺测处理 |
| 7 | 03 的天气日汇总与连接 | 工作日比较、关联图与限制说明 | `resample`、连接键与连接行数 |
| 8 | 补齐报告、重启全跑、项目验收 | 三份报告与可复跑 Notebook | 函数复用、SQLite 入门、Git 选学 |

SQLite 只做一个小练习：把 Chipotle 清洗后的明细表写入本地 SQLite，再用一条 `SELECT ... GROUP BY ...` 查询核对 pandas 的商品汇总结果；数据库写入 `outputs/`，不把教师原始资料另存进练习数据库。SQL 用于理解表和查询，不要求部署数据库服务。

当前专用环境已经可用，无需重新安装。根目录 `requirements.txt` 记录了验证时的直接依赖版本，方便以后重建；它不是包含全部间接依赖的锁文件。

Git 为选学，项目尚未初始化 Git 仓库。理解版本历史后再自行决定是否初始化；原始教师 CSV、可识别教师的导出内容和本地生成物不要随练习公开提交。没有学习 Git 不影响完成主线。

## 6. 最终交付

- 完成后的 `notebooks/01`、`02`、`03`，保存前执行 Restart Kernel and Run All，并检查自测没有仍被跳过的待完成项。
- `outputs/` 中自己的汇总表与图；不要覆盖 `outputs/reference/`。
- 参照 `reports/report_template.md` 分别写三个项目报告，包含问题、数据范围、方法、检查、发现证据和限制。模板留白需要自己填写，不把示例问题当作分析发现。
- 能解释至少一处清洗决策、一次失败检查如何修正，以及一个不能从现有数据推出的结论。

数据下载记录与材料来源见 [SOURCES.md](SOURCES.md)。使用旧教程中的示例时，以当前专用环境运行结果为准，不为迁就旧代码随意降级整个环境。
