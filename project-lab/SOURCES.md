# 数据、教学材料与许可说明

本项目把本地新编教学内容、第三方教程、公共数据快照和用户自有数据分别记录。教程仓库的许可声明不自动证明其中每份数据的独立许可；文件可以下载，也不等于可以不附条件地重新发布。

## 1. 本地新编教学内容

本项目新编的使用说明、任务提示、教学组织、参考解答、验收代码和报告模板，除具体文件另有声明外，按 [Creative Commons Attribution-ShareAlike 4.0 International（CC BY-SA 4.0）](https://creativecommons.org/licenses/by-sa/4.0/) 提供，作为教学适配的保守一致安排。再利用时保留本项目标题、来源说明与相关署名，标明修改，并遵守相同方式共享要求。

这一安排仅覆盖本地新编内容，不替换第三方材料原有许可，不替第三方原始数据或用户自有 CSV 授予权利。第三方作者与来源见下文；本项目的教学内容和第三方材料不能混为同一来源。

## 2. pandas_exercises：练习组织参考

- 作者与仓库：Guilherme Samora，[guipsamora/pandas_exercises](https://github.com/guipsamora/pandas_exercises)。
- 仓库许可：BSD 3-Clause，保存的许可文件含 `Copyright (c) 2018, Guilherme Samora`。
- 本项目用途：借鉴分主题、分步骤练习与自行验证的组织思路，未复制原题文本。
- 本地保留：`data/raw/pandas_exercises_LICENSE.txt`，后续整理项目时不要删除。

Chipotle 文件的实际下载来源是下文的 DAT8 地址，不能把 pandas_exercises 的 BSD 许可直接当作该数据文件已确认的独立许可。

## 3. Chipotle 点餐数据

- 实际下载地址：[justmarkham/DAT8 的 chipotle.tsv](https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv)。
- 所属教学仓库：[justmarkham/DAT8](https://github.com/justmarkham/DAT8)。
- 本地文件：`data/raw/chipotle.tsv`。
- 本地教学快照规模：4,622 行、5 列，读取时使用制表符分隔；以文件解析结果为准。
- 本项目用途：练习字符串清理、订单分组、商品排行、金额核对与可视化。

该文件作为教学用快照记录。**本项目尚未确认这份数据的独立许可**；如需将数据文件随公开仓库、课程包或其他作品再次发布，应另行核查上游权利说明与适用条件，不以其他教程仓库的许可证替代。

## 4. pandas-cookbook：自行车与天气

- 作者与仓库：Julia Evans，[jvns/pandas-cookbook](https://github.com/jvns/pandas-cookbook)。
- 仓库声明：CC BY-SA 4.0；本地保存的仓库 README 见 `data/raw/pandas_cookbook_README.md`。
- 原始数据出处与取得说明：[上游 cookbook/data/README.md](https://github.com/jvns/pandas-cookbook/blob/master/cookbook/data/README.md)。发布或扩展数据时应继续核对该说明中的原始机构和使用条件。

| 数据 | 实际下载地址 | 本地文件与快照规模 | 来源与教学用途 |
| --- | --- | --- | --- |
| Montreal 自行车计数 | [bikes.csv](https://raw.githubusercontent.com/jvns/pandas-cookbook/master/cookbook/data/bikes.csv) | `data/raw/bikes.csv`，310 行、10 列 | 原始机构为 Montreal 市；练习日期解析、站点计数、工作日比较与趋势 |
| Montreal 2012 年小时天气 | [weather_2012.csv](https://raw.githubusercontent.com/jvns/pandas-cookbook/master/cookbook/data/weather_2012.csv) | `data/raw/weather_2012.csv`，8,784 行、8 列 | 加拿大气象数据；原始机构、站点与取得方式以源数据说明为准，练习小时到日级聚合与连接 |

自行车日期覆盖范围在 Notebook 中解析后核对，不因为文件名出现 2012 就当作完整全年。天气与自行车是不同粒度的观测，分析前要明确站点、日期和每日有效小时数。

仓库 README 声明的 CC BY-SA 4.0 是本项目保留的上游声明。**不要据此宣称所有原始数据都单独采用 CC0，或已经逐一完成独立许可核验**。对外使用时保留仓库、作者和原始机构出处，并核查原始来源的要求。

## 5. joyful-pandas：中文查阅补充

- 项目：[Datawhale / joyful-pandas](https://github.com/datawhalechina/joyful-pandas)。
- 本项目用途：作为中文概念与 API 查阅补充，未复制其教程文本、题目或答案。
- 阅读方式：遇到索引、分组、连接、时间序列等概念时按需查阅，不要求先完整读完再做本项目。

教程示例可能对应较早的 pandas 版本。请在本项目的 Python 3.12 专用环境中验证示例行为，结合当前报错与 API 说明修改，不因单个旧示例失败就随意调整整个环境。

## 6. 用户已有教师标签 CSV

- 输入位置：项目上一级的 `external500_old_vs_new.csv`，由用户现有材料提供。
- 约定规模：500 行、12 列，实际结构由项目二读取后核对。
- 使用方式：直接从上一级读取，不复制到 `data/raw/`，不把原始教师资料随项目发布。
- 来源边界：它不是上述公共仓库提供的数据；本项目不为它附加 BSD、CC BY-SA、CC0 或其他开源许可。

分析结果以汇总与必要的去标识信息为主；文件中的姓名、文本、教师 ID 等信息不会因为用于学习而自动取得公开发布授权。是否共享原始文件及记录级结果，由其权利人与适用授权决定。

## 7. 下载清单与复现

`data/raw/manifest.json` 保存公共快照和保留说明文件的下载 URL、文件字节数与 SHA256。核验时优先以清单中的文件名找到本地文件，再比较字节数与哈希。

清单中的数据下载地址是：

```text
chipotle.tsv
https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv

bikes.csv
https://raw.githubusercontent.com/jvns/pandas-cookbook/master/cookbook/data/bikes.csv

weather_2012.csv
https://raw.githubusercontent.com/jvns/pandas-cookbook/master/cookbook/data/weather_2012.csv
```

另外保存的两份来源文件也在清单内：

- `pandas_exercises_LICENSE.txt`：来自 pandas_exercises 仓库的 `LICENSE`。
- `pandas_cookbook_README.md`：来自 pandas-cookbook 仓库的根目录 `README.md`。

URL 中的 `master` 分支会随上游更新；相同 URL 将来不保证返回相同内容。本地 SHA256 用来辨认当前快照，不证明内容已获某种许可，也不能代替版本与来源说明。清单未记录的下载日期或提交号不在本说明中编造；如更新数据，应重新记录来源和哈希，并重新验证 Notebook 结论。

## 8. 再使用时保留什么

保留本说明、本地上游许可与 README、下载清单和必要作者署名；区分自己修改的内容与上游原作。重新发布数据前，单独核查数据原始来源的条件。用户自有教师 CSV 及其原始内容不纳入本项目新编教学内容的许可范围。
