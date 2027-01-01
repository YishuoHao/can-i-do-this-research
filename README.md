# Can I do this research?

**读懂了一篇论文，离自己动手做还差什么？**

方法里写着如何分析一张地图，翻到致谢，才发现这张地图来自合作者。**Can I do this research?** 是一款帮助研究生评估选题可行性的 Codex Skill。给它一篇论文 PDF，它会从方法、图表、致谢和数据声明中梳理材料、数据、仪器、软件与算力需求，将资源的来源、用途和重要性整理成一张中文研究资源需求表（JPG）。选题时，你可以拿着这张表和导师逐项确认，哪些条件已经具备，哪些需要合作，缺了哪一项会让核心结论无法验证。

[下载 Skill](https://github.com/YishuoHao/can-i-do-this-research/releases/latest) · [安装与使用](#安装与使用) · [查看高清示例](examples/ziter-2019.jpg)

## 真实案例｜夏天，树多的街区能凉快多少？

假设你从林荫道出发，骑了半小时到达一片露天停车场，温度计的读数升高了。**有多少温差来自街道环境，又有多少是因为这半小时里整座城市都在升温？**

在美国麦迪逊市，[Ziter 等人（PNAS，2019）](https://doi.org/10.1073/pnas.1817561116)骑车每秒记录一次气温和位置。为了比较先后经过的街区，团队用每次测得的气温减去市中心 **5 个固定测温点**在同一时刻的平均气温。接着，他们把测量点叠加到地图上，分析周围树冠、屋顶和路面所占的比例与气温的关系。开头提到的那张地图正是这项研究用到的**树冠覆盖图**。

| 你想做哪一步？ | 优先确认的条件 |
| --- | --- |
| 在自己的城市重新观测 | 能否取得同步的固定点气温记录和米级地表覆盖图？能否组装车载测温设备，安排多次骑行？原团队在 10 条路线上完成了 64 次日间骑行，另有 12 次夜间骑行。 |
| 用作者的数据重做统计分析 | 先核对 [EDI 存档的数据和脚本](https://portal.edirepository.org/nis/mapbrowse?packageid=edi.314.2)，准备 R 和 mgcv 包。若要从头计算各测温点周围的树冠和不透水面覆盖率，还要确认能否获得原始地图，并准备 QGIS 等空间分析工具。 |

[阅读论文 PDF](https://dgoc1crjg96rn.cloudfront.net/wp-content/uploads/sites/43/2021/12/Ziter_etalPNAS2019_UrbanHeat-1.pdf) · [查看资源清单 JSON](examples/ziter-2019.json) · [打开原图 JPG](examples/ziter-2019.jpg)

![Ziter 等人骑行测温研究的资源需求表，涵盖车载设备、观测路线与固定参照点、街区地图和统计建模](examples/ziter-2019.jpg)

本表按完整开展原研究评估。论文没有报告电脑配置，作者将数据分成 100 组分别建模，据此将算力估为“办公电脑”。二维码指向原文列出的 EDI 存档，访问时可能需要人机验证，文件清单和下载状态尚未核实。

## 如何读表

先看表头的核心门槛、实验条件和算力需求，再看每项资源右侧的蓝色短柱。重要性取决于缺少这项能力会影响哪些研究结论，与设备价格无关。

| 重要性 | 判断依据 |
| --- | --- |
| 必需 | 缺少这项能力，核心实验或主要结论无法成立 |
| 重要 | 关键对照或部分验证会受影响 |
| 辅助 | 影响补充分析、展示或拓展工作 |

例如，连续记录气温和位置是这项研究的必需能力。选用能达到相同精度和采样频率的设备，也可以满足这一需求。

## 安装与使用

1. 从 [Releases](https://github.com/YishuoHao/can-i-do-this-research/releases/latest) 下载 `can-i-do-this-research-v*.zip`，解压后将其中的 `can-i-do-this-research` 文件夹放入 `$CODEX_HOME/skills`，默认位置为 `~/.codex/skills`。也可以从本仓库直接复制 [技能目录](skills/can-i-do-this-research)。
2. 在可供 Codex 使用的 Python 3.10+ 环境中进入技能目录，运行 `python -m pip install -r requirements.txt`。安装可显示中文的字体，例如 Noto Sans SC。可用 `RESEARCH_FONT` 指向本机字体文件。
3. 重新打开 Codex，附上论文 PDF，试试下面的提问。一次给出多篇论文时，每篇单独生成一张 JPG。

**评估整个选题**

> 用 `$can-i-do-this-research` 分析这篇论文，生成研究资源需求表。哪些材料要自己制备？哪些数据需要合作获取？请指出最先要确认的三个条件。

**只重做数据分析**

> 用 `$can-i-do-this-research` 分析这篇论文。我只打算用作者公开的数据重做统计分析，请按这个范围重新评估资源的重要性，并说明还缺哪些文件或软件。

## 本地试跑

在仓库根目录中运行以下命令，使用示例 JSON 重新生成上面的图片并运行测试。

```sh
python -m pip install -r skills/can-i-do-this-research/requirements.txt
python skills/can-i-do-this-research/scripts/render_report.py examples/ziter-2019.json -o output/ziter-2019.jpg
python -m unittest discover -s tests
```

Codex 负责阅读论文、判断资源与证据强度。`read_paper.py` 提取本地 PDF 的文字和链接，扫描件需另行识别。`render_report.py` 将[结构化清单](skills/can-i-do-this-research/references/report.md)排成中文 JPG。两个脚本均在本地运行，不上传文件，也不访问二维码中的网址。

论文没有给出硬件规格时，算力档位来自任务规模估计，证据不足时标记为“信息不足”。公开数据入口以论文声明和核验结果为准，访问条件可能变化。
