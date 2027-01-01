# Can I do this research?

把论文 PDF 交给 Codex，生成一张适合选题讨论的中文研究资源需求表。每项资源都说明获取方式、用途，以及缺少它会影响哪部分研究。

> 试着问「用 $can-i-do-this-research 分析这篇论文，生成 JPG。哪些样品要自制？仪器能否共享？数据可以直接下载吗？」

## 读表

表头先给出本项研究的核心门槛、实验条件和算力需求。右侧短柱越高，缺少该资源对核心结论的影响越大。

| 重要性 | 判断依据 |
| --- | --- |
| 必需 | 缺少这项能力，核心实验或主要结论无法成立 |
| 重要 | 关键对照或部分验证会受影响 |
| 辅助 | 影响补充分析、展示或拓展工作 |

重新采集观测数据和分析存档数据的门槛可能相差很大。默认评估原研究。只打算复析公开数据时，请在提问中限定范围。

## 示例

下面的校园测温研究为虚构示例。[查看示例输入](examples/campus.json)。对有明确公开数据入口的论文，报告底部还会附数据集名称和二维码。

![校园树荫与路面温度研究的资源需求表示例](examples/campus.jpg)

## 安装

1. 从 [Releases](https://github.com/YishuoHao/can-i-do-this-research/releases) 获取技能压缩包，将其中的 `can-i-do-this-research` 文件夹放入 `$CODEX_HOME/skills`，默认位置为 `~/.codex/skills`。也可以从本仓库直接复制 [技能目录](skills/can-i-do-this-research)。
2. 在可供 Codex 使用的 Python 3.10+ 环境中进入技能目录，运行 `python -m pip install -r requirements.txt`。安装可显示中文的字体，例如 Noto Sans SC。可用 `RESEARCH_FONT` 指向本机字体文件。
3. 重新打开 Codex，附上 PDF，输入 `$can-i-do-this-research` 和分析范围。一次给出多篇论文时，每篇单独生成 JPG。

## 本地试跑

在仓库根目录中运行以下命令，检查排版和字体。

```sh
python -m pip install -r skills/can-i-do-this-research/requirements.txt
python skills/can-i-do-this-research/scripts/render_report.py examples/campus.json -o output/campus.jpg
python -m unittest discover -s tests
```

Codex 负责阅读论文、判断资源与证据强度。`read_paper.py` 提取本地 PDF 的文字和链接，扫描件需另行识别。`render_report.py` 将[结构化清单](skills/can-i-do-this-research/references/report.md)排成中文 JPG。两个脚本均在本地运行，不上传文件，也不访问二维码中的网址。

论文没有给出硬件规格时，算力档位来自任务规模估计，证据不足时标记为“信息不足”。公开数据入口以论文声明和核验结果为准，访问条件可能变化。
