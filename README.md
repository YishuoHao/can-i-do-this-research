# Can I do this research?

**读懂了一篇论文，离自己动手做还差什么？**

做一块能反复弯折的太阳能电池，哪些材料买得到，哪些得自己合成？一项研究里用到的地图数据能否公开获取？有了开源 AI 模型，还得手工描多少个细胞？这些决定选题能否做下去的细节，往往分散在论文的方法、图表、致谢和数据声明里。

**Can I do this research?** 是一款帮助研究生评估选题可行性的 AI 技能（Skill）。给它一篇论文 PDF，它会梳理材料、数据、仪器、软件与算力需求，将资源的来源、用途和重要性整理成一张中文研究资源需求表（JPG）。选题时，你可以拿着这张表和导师逐项确认，哪些条件已经具备，哪些需要合作，缺了哪一项会让核心结论无法验证。

[安装与使用](#安装与使用) · [查看三个案例](#真实案例) · [如何读表](#如何读表) · [下载 Skill](https://github.com/YishuoHao/can-i-do-this-research/releases/latest)

## 安装与使用

**1. 安装 Skill**

请向你的 AI 助手（Codex、Claude Code 等）发送下面这段话。请确保助手可以联网、读写本地文件并运行命令。

```text
请帮我安装这个 Skill，让我在本机的所有项目中都能使用。
https://github.com/YishuoHao/can-i-do-this-research/tree/main/skills/can-i-do-this-research
请配置好依赖和中文字体，再用仓库中的 examples/li-2023.json 生成一张 JPG，确认中文显示正常。
```

**2. 分析论文**

安装完成后，附上论文 PDF 或提供文件路径，发送下面这段话。

```text
请用 can-i-do-this-research 分析这篇论文，生成中文研究资源需求表（JPG）。
开展这项研究，我最先要确认哪三个条件？
```

只打算分析公开数据？在提问末尾加一句“我只想用作者公开的数据重做分析，请按这个范围评估”。

<details>
<summary>手动安装与本地测试（可选）</summary>

### 手动安装

1. 从 [Releases](https://github.com/YishuoHao/can-i-do-this-research/releases/latest) 下载 `can-i-do-this-research-v*.zip` 并解压，或直接复制仓库中的 [技能文件夹](skills/can-i-do-this-research)。
2. 把完整的 `can-i-do-this-research` 文件夹放入当前助手的个人技能目录。[Codex](https://developers.openai.com/codex/skills/) 使用 `~/.agents/skills/`，[Claude Code](https://code.claude.com/docs/en/skills) 使用 `~/.claude/skills/`。
3. 进入该文件夹，在助手能使用的 Python 3.10+ 环境中运行 `python -m pip install -r requirements.txt`。确保有可用的中文字体，例如 Noto Sans SC。也可以用环境变量 `RESEARCH_FONT` 指定字体文件。
4. 如果助手没有识别到新技能，重启助手后再试。也可以在 Codex 输入 `$can-i-do-this-research`，或在 Claude Code 输入 `/can-i-do-this-research`。

### 本地测试

如果已下载完整仓库，可在仓库根目录运行以下命令，重新生成三张示例报告并运行测试。

```sh
python -m pip install -r skills/can-i-do-this-research/requirements.txt
python skills/can-i-do-this-research/scripts/render_report.py examples/li-2023.json -o output/li-2023.jpg
python skills/can-i-do-this-research/scripts/render_report.py examples/ziter-2019.json -o output/ziter-2019.jpg
python skills/can-i-do-this-research/scripts/render_report.py examples/cellpose-2022.json -o output/cellpose-2022.jpg
python -m unittest discover -s tests
```

AI 助手负责阅读论文、判断资源与证据强度。`read_paper.py` 提取本地 PDF 的文字和链接，扫描件需另行识别。`render_report.py` 将[结构化清单](skills/can-i-do-this-research/references/report.md)排成中文 JPG。两个脚本均在本地运行，不上传文件，也不访问二维码中的网址。

论文没有给出硬件规格时，算力档位来自任务规模估计，证据不足时标记为“信息不足”。公开数据入口以论文声明和核验结果为准，访问条件可能变化。

</details>

## 真实案例

| 真实案例 | 选题前先确认什么？ | 高清报告 |
| --- | --- | --- |
| [案例一 · 柔性钙钛矿太阳能电池](#案例一-柔性钙钛矿太阳能电池) | 能否合成界面材料、制备电池并测量弯折后的效率？ | [查看 JPG](examples/li-2023.jpg) |
| [案例二 · 城市骑行测温](#案例二-城市骑行测温) | 能否取得同步气温记录和米级地表覆盖图？ | [查看 JPG](examples/ziter-2019.jpg) |
| [案例三 · AI 辅助细胞分割](#案例三-ai-辅助细胞分割) | 谁来核对细胞轮廓？怎样留出独立测试图？ | [查看 JPG](examples/cellpose-2022.jpg) |

## 案例一 柔性钙钛矿太阳能电池

**弯折一万次，太阳能电池还能保留多少发电效率？**

柔性太阳能电池由多层薄膜叠成。反复弯折时，薄膜之间的界面容易开裂。[Li 等人（Nature Communications，2023）](https://doi.org/10.1038/s41467-023-41931-1)自己合成了一种超支化聚合物，把它涂在氧化锡和钙钛矿之间，像一层能随电池弯曲的胶。

在弯曲半径为 3 毫米、循环 10,000 次的测试中，加了这层材料的电池保留了初始光电转换效率的 **88.9%**，对照组保留了 **35.5%**。两个百分数都以各组弯折前的效率为基准。论文图 5h 的误差棒表示两件器件测量结果的标准差。

| 你想验证什么？ | 优先确认的条件 |
| --- | --- |
| 能否做出这层黏合材料？ | 团队向试剂商购买亚甲基双丙烯酰胺（MBA）和己二胺，自行合成聚合物。除原料外，还需确认能否完成真空干燥，并用核磁共振氢谱和红外光谱鉴定产物。 |
| 电池能否经受反复弯折？ | 用购入的柔性导电基底制备两组电池，一组加黏合层，另一组作对照。制备需要氮气手套箱、旋涂机和热蒸镀设备。用定半径弯折仪做循环测试，定期把电池放平，在校准的太阳光模拟器下用源表复测效率。 |
| 电池为什么更耐弯折？ | 另外制作双悬臂梁试样，测量界面断裂能，用扫描电镜观察裂纹。若要复核弯曲应力分布，还需测量各层的弹性模量并做有限元模拟。 |
| 电池破损后是否减少铅泄漏？ | 需要做破损器件的浸泡对照，用电感耦合等离子体质谱仪（ICP-MS）测量水中铅浓度。可先向学校公共仪器平台确认能否接收这类样品。 |

[阅读论文 PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10576085.1/PMC10576085.1.pdf) · [补充材料](https://pmc-oa-opendata.s3.amazonaws.com/PMC10576085.1/41467_2023_41931_MOESM1_ESM.pdf) · [Figshare 源数据](https://doi.org/10.6084/m9.figshare.24101076) · [查看资源清单 JSON](examples/li-2023.json) · [打开原图 JPG](examples/li-2023.jpg)

![柔性钙钛矿太阳能电池研究资源需求表，涵盖原料采购、材料合成、器件制备和性能测试](examples/li-2023.jpg)

论文未披露有限元模拟软件、网格规模或硬件配置。表中的“高性能办公电脑”按薄膜弯曲模拟和常规数据分析估计。只想复核弯折结果时，用电子表格打开 `Source Data.xlsx` 中的 `Figure 5h` 即可。

> **数据核对说明**　图 5h 的弯折数据与源数据表一致。图 6b 中对照组在 180 分钟时的铅浓度读数约为 0.33 ppm，源数据表 `Figure 6b` 中对应值为 0.5489 ppm。对于铅泄漏，本案例只列出检测条件。

## 案例二 城市骑行测温

**夏天，树多的街区能凉快多少？**

假设你从林荫道出发，骑了半小时到达一片露天停车场，温度计的读数升高了。**有多少温差来自街道环境，又有多少是因为这半小时里整座城市都在升温？**

在美国麦迪逊市，[Ziter 等人（PNAS，2019）](https://doi.org/10.1073/pnas.1817561116)骑车每秒记录一次气温和位置。为了比较先后经过的街区，团队用每次测得的气温减去市中心 **5 个固定测温点**在同一时刻的平均气温。接着，他们把测量点叠加到地图上，分析周围树冠、屋顶和路面所占的比例与气温的关系。论文致谢还提到，用于计算树冠覆盖率的精细地图来自合作者。

| 你想做哪一步？ | 优先确认的条件 |
| --- | --- |
| 在自己的城市重新观测 | 能否取得同步的固定点气温记录和米级地表覆盖图？能否组装车载测温设备，安排多次骑行？原团队在 10 条路线上完成了 64 次日间骑行，另有 12 次夜间骑行。 |
| 用作者的数据重做统计分析 | 先核对 [EDI 存档的数据和脚本](https://portal.edirepository.org/nis/mapbrowse?packageid=edi.314.2)，准备 R 和 mgcv 包。若要从头计算各测温点周围的树冠和不透水面覆盖率，还要确认能否获得原始地图，并准备 QGIS 等空间分析工具。 |

[阅读论文 PDF](https://dgoc1crjg96rn.cloudfront.net/wp-content/uploads/sites/43/2021/12/Ziter_etalPNAS2019_UrbanHeat-1.pdf) · [查看资源清单 JSON](examples/ziter-2019.json) · [打开原图 JPG](examples/ziter-2019.jpg)

![Ziter 等人骑行测温研究的资源需求表，涵盖车载设备、观测路线与固定参照点、街区地图和统计建模](examples/ziter-2019.jpg)

本表按完整开展原研究评估。论文没有报告电脑配置，作者将数据分成 100 组分别建模，据此将算力估为“办公电脑”。二维码指向原文列出的 EDI 存档，访问时可能需要人机验证，文件清单和下载状态尚未核实。

## 案例三 AI 辅助细胞分割

**有了预训练模型，还要手工描多少个细胞？**

显微镜拍了上千张照片，AI 却总把紧挨着的两个细胞认成一个。要让模型学会实验室的标注标准，得从头把所有轮廓都画一遍吗？

在 [Pachitariu 和 Stringer 的 Cellpose 2.0 研究（Nature Methods，2022）](https://doi.org/10.1038/s41592-022-01663-4)中，研究者用同一组 5 张 TissueNet 组织图像做了对照。全部手工标注要画 **663 个细胞区域**。改用预训练模型先画轮廓，再由人逐张纠错、重新训练模型，研究者手绘了 **167 个区域**。这组实验的手绘数量减少了约 75%，具体工作量还会随图像质量、细胞密度和标注标准而变化。

| 你想做哪一步？ | 优先确认的条件 |
| --- | --- |
| 用公开图像复核标注工作量 | 从[作者共享的训练图、测试图和标注](https://doi.org/10.6084/m9.figshare.20510016.v1)入手。要比较实际耗时，还得安排标注者分别完成两种任务，记录手绘次数与用时。 |
| 让模型适应本实验室的图像 | 准备有代表性的图像，约定哪些细胞要标、相邻细胞的边界怎么画。留出一批不参与训练的测试图，用来检查漏检和误检。 |
| 比较不同训练方法 | 准备预训练权重和从头训练的对照组，分别采用交互纠错与全手工标注，再用同一套测试标准比较四组结果。 |

[阅读论文 PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC9718665.1/PMC9718665.1.pdf) · [作者代码库](https://github.com/MouseLand/cellpose) · [查看资源清单 JSON](examples/cellpose-2022.json) · [打开原图 JPG](examples/cellpose-2022.jpg)

![Cellpose 2.0 研究资源需求表，涵盖显微图像、人工标注、训练软硬件和独立验证](examples/cellpose-2022.jpg)

表中的 **RTX 2070** 是作者在交互式训练中使用的显卡。论文也说明 CPU 可以完成这一环节，重训时间较长。两组示例各约 1 至 2 小时，仅指用户参与交互标注和训练的时间。复现原论文时请核对 Cellpose 2.0 的软件版本和模型权重。

**公开数据入口**　[交互标注样本](https://doi.org/10.6084/m9.figshare.20510016.v1) · [TissueNet 组织荧光图像](https://datasets.deepcell.org/data) · [LIVECell 活细胞图像](https://sartorius-research.github.io/LIVECell/) · [Cellpose 训练集](https://www.cellpose.org/dataset)（需填写邮箱并确认使用条款）

## 如何读表

先看表头的核心门槛、实验条件和算力需求，再看每项资源右侧的蓝色短柱。重要性取决于缺少这项能力会影响哪些研究结论，与设备价格无关。

| 重要性 | 判断依据 |
| --- | --- |
| 必需 | 缺少这项能力，核心实验或主要结论无法成立 |
| 重要 | 关键对照或部分验证会受影响 |
| 辅助 | 影响补充分析、展示或拓展工作 |

例如，验证电池能否经受一万次弯折，**必需**的是控制弯曲半径、重复弯折并复测效率的能力。扫描电镜有助于解释薄膜为何开裂，因此列为**重要**。表中的仪器型号来自原文，评估实验室条件时，也可以考虑能完成同等测量的设备。
