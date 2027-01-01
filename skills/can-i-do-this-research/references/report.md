# 排版输入

使用 UTF-8 JSON，一篇论文对应一个对象。下例节选自 [Ziter 等人关于夏季街区气温的研究](https://doi.org/10.1073/pnas.1817561116)的[完整资源清单](https://github.com/YishuoHao/can-i-do-this-research/blob/main/examples/ziter-2019.json)，仅保留固定测温点一项和论文列出的数据存档。

```json
{
  "topic": "夏天，树多的街区能凉快多少？",
  "title": "Scale-dependent interactions between tree canopy cover and impervious surfaces reduce daytime urban heat during summer",
  "citation": "Carly D. Ziter 等 · PNAS 116(15), 7575–7580 (2019)",
  "doi": "10.1073/pnas.1817561116",
  "bottleneck": "同步测温与米级地表覆盖图",
  "conditions": "骑行实测、空间分析",
  "compute": "办公电脑",
  "compute_basis": "estimated",
  "groups": [
    {
      "name": "观测路线与固定参照点",
      "items": [
        {
          "name": "固定测温点",
          "source": "同步观测",
          "detail": "用沿途读数减去市中心 5 个固定点同一时刻的均温。",
          "level": 3
        }
      ]
    }
  ],
  "datasets": [
    {
      "name": "美国麦迪逊市夏季骑行测温数据与分析脚本",
      "label": "Environmental Data Initiative  ·  edi.314.2",
      "url": "https://portal.edirepository.org/nis/mapbrowse?packageid=edi.314.2"
    }
  ]
}
```

## 填写约定

- `topic` 为中文短题名，`title` 保留论文原题，`citation` 用作者、期刊、年份和卷页等可确认的信息。缺正式日期时可明确标为录用或预印本。存在 DOI 时加 `"doi": "10.…/…"`，省略网址前缀。论文未列 DOI 时不填该键。
- `bottleneck` 建议 16 个汉字以内。`conditions` 和 `compute` 尽量用短语，具体设备清单和型号可自动换行。`compute_basis` 填 `reported`（论文明确给出）、`estimated`（按任务推断）或 `unknown`（证据不足）。这个字段只用于向用户说明证据强弱。
- `groups` 的顺序就是排版顺序，每组至少一行。通常 3–5 组、8–14 行即可说明一篇论文。先合并用途相同的耗材，不能为了凑数增删关键环节。建议 `name` 不超过 8 个汉字，`source` 不超过 5 个汉字，如“商用器件”“团队自制”“平台共享”“受限申请”“来源未说明”。`detail` 用一句话说明具体资源与用途，尽量不超过 28 个汉字，最多排两行。
- `level` 为整数 3（必需）、2（重要）或 1（辅助）。例如购买的温度记录仪可以更换品牌，但若连续温度记录是唯一主要终点，测量能力仍属必需。
- `datasets` 可省略或填空数组。每个条目包括 `name`（数据集简称）、`label`（存档平台、DOI 或登录号）和 `url`（公开 HTTP 或 HTTPS 入口）。按当前论文核实每个条目，避免临时下载令牌、受限地址、猜测的链接和站点首页。二维码按给定 URL 本地生成。脚本检查编码后的图案，不核实在线访问状态。
- `--font` 或环境变量 `RESEARCH_FONT` 可指定本机中文字体文件，如 Noto Sans SC。字体缺字时优先换用覆盖相关字符的字体。输出宽 3200 像素，高度随正文和公开数据集数量调整。
