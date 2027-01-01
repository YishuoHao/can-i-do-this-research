# 排版输入

使用 UTF-8 JSON，一篇论文对应一个对象。这里用一条虚构的校园观测记录演示结构。

```json
{
  "topic": "夏季树荫对校园步道表面温度的影响",
  "title": "Summer pavement temperatures along shaded campus paths",
  "citation": "虚构示例 · 校园环境观测",
  "bottleneck": "树荫与日照点位的同步观测",
  "conditions": "野外实验",
  "compute": "办公电脑",
  "compute_basis": "estimated",
  "groups": [
    {
      "name": "现场观测",
      "items": [
        {
          "name": "红外测温仪",
          "source": "团队实测",
          "detail": "在配对点位同步测量路面温度，保留时间和位置记录。",
          "level": 3
        }
      ]
    }
  ],
  "datasets": []
}
```

## 填写约定

- `topic` 为中文短题名，`title` 保留论文原题，`citation` 用作者、期刊、年份和卷页等可确认的信息。缺正式日期时可明确标为录用或预印本。存在 DOI 时加 `"doi": "10.…/…"`，省略网址前缀。论文未列 DOI 时不填该键。
- `bottleneck` 建议 16 个汉字以内。`conditions` 和 `compute` 尽量用短语，具体设备清单和型号可自动换行。`compute_basis` 填 `reported`（论文明确给出）、`estimated`（按任务推断）或 `unknown`（证据不足）。这个字段只用于向用户说明证据强弱。
- `groups` 的顺序就是排版顺序，每组至少一行。通常 3–5 组、8–14 行即可说明一篇论文。先合并用途相同的耗材，不能为了凑数增删关键环节。建议 `name` 不超过 8 个汉字，`source` 不超过 5 个汉字，如“商用器件”“团队自制”“平台共享”“受限申请”“来源未说明”。`detail` 用一句话说明具体资源与用途，尽量不超过 28 个汉字，最多排两行。
- `level` 为整数 3（必需）、2（重要）或 1（辅助）。例如购买的温度记录仪可以更换品牌，但若连续温度记录是唯一主要终点，测量能力仍属必需。
- `datasets` 可省略或填空数组。每个条目包括 `name`（数据集简称）、`label`（存档平台、DOI 或登录号）和 `url`（公开 HTTP 或 HTTPS 入口）。例如 `{"name":"观测数据集简称","label":"存档平台与登录号","url":"https://example.org/dataset"}` 仅演示结构。必须替换为核实的实际值。避免临时下载令牌、受限地址、猜测的链接和站点首页。二维码按给定 URL 本地生成。脚本检查编码后的图案，不核实在线访问状态。
- `--font` 或环境变量 `RESEARCH_FONT` 可指定本机中文字体文件，如 Noto Sans SC。字体缺字时优先换用覆盖相关字符的字体。输出宽 3200 像素，高度随正文和公开数据集数量调整。
