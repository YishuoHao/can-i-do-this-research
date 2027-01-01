# Can I do this research?

**读懂了一篇论文，离自己动手做还差什么？**

骑车测气温，为什么还得找固定测温点？有了开源 AI 模型，还得手工描多少个细胞？这些决定选题能否做下去的细节，往往分散在论文的方法、图表、致谢和数据声明里。

**Can I do this research?** 是一款帮助研究生评估选题可行性的 Codex Skill。给它一篇论文 PDF，它会梳理材料、数据、仪器、软件与算力需求，将资源的来源、用途和重要性整理成一张中文研究资源需求表（JPG）。选题时，你可以拿着这张表和导师逐项确认，哪些条件已经具备，哪些需要合作，缺了哪一项会让核心结论无法验证。

[下载 Skill](https://github.com/YishuoHao/can-i-do-this-research/releases/latest) · [安装与使用](#安装与使用) · [如何读表](#如何读表)

| 真实案例 | 选题前先确认什么？ | 高清报告 |
| --- | --- | --- |
| [案例一 · 城市骑行测温](#案例一-城市骑行测温) | 能否取得同步气温记录和米级地表覆盖图？ | [查看 JPG](examples/ziter-2019.jpg) |
| [案例二 · AI 辅助细胞分割](#案例二-ai-辅助细胞分割) | 谁来核对细胞轮廓？怎样留出独立测试图？ | [查看 JPG](examples/cellpose-2022.jpg) |

## 案例一 城市骑行测温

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

## 案例二 AI 辅助细胞分割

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

在城市测温案例中，**必需**的是连续、同步记录气温和位置的能力，达到同等精度和采样频率的设备也能胜任。在细胞分割案例中，显卡可以加快交互训练，因此列为**重要**。独立测试图关系到能否验证模型在新图像上的表现，因此列为**必需**。

## 安装与使用

1. 从 [Releases](https://github.com/YishuoHao/can-i-do-this-research/releases/latest) 下载 `can-i-do-this-research-v*.zip`，解压后将其中的 `can-i-do-this-research` 文件夹放入 `$CODEX_HOME/skills`，默认位置为 `~/.codex/skills`。也可以从本仓库直接复制 [技能目录](skills/can-i-do-this-research)。
2. 在可供 Codex 使用的 Python 3.10+ 环境中进入技能目录，运行 `python -m pip install -r requirements.txt`。安装可显示中文的字体，例如 Noto Sans SC。可用 `RESEARCH_FONT` 指向本机字体文件。
3. 重新打开 Codex，附上论文 PDF，试试下面的提问。一次给出多篇论文时，每篇单独生成一张 JPG。

**评估整个选题**

> 用 `$can-i-do-this-research` 分析这篇论文，生成研究资源需求表。哪些材料要自己制备？哪些数据需要合作获取？请指出最先要确认的三个条件。

**只重做数据分析**

> 用 `$can-i-do-this-research` 分析这篇论文。我只打算用作者公开的数据重做统计分析，请按这个范围重新评估资源的重要性，并说明还缺哪些文件或软件。

## 本地试跑

在仓库根目录中运行以下命令，用两份示例 JSON 重新生成报告并运行测试。

```sh
python -m pip install -r skills/can-i-do-this-research/requirements.txt
python skills/can-i-do-this-research/scripts/render_report.py examples/ziter-2019.json -o output/ziter-2019.jpg
python skills/can-i-do-this-research/scripts/render_report.py examples/cellpose-2022.json -o output/cellpose-2022.jpg
python -m unittest discover -s tests
```

Codex 负责阅读论文、判断资源与证据强度。`read_paper.py` 提取本地 PDF 的文字和链接，扫描件需另行识别。`render_report.py` 将[结构化清单](skills/can-i-do-this-research/references/report.md)排成中文 JPG。两个脚本均在本地运行，不上传文件，也不访问二维码中的网址。

论文没有给出硬件规格时，算力档位来自任务规模估计，证据不足时标记为“信息不足”。公开数据入口以论文声明和核验结果为准，访问条件可能变化。
