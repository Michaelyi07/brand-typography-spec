# 文字样式清单（18 个，命名约定 text/类别/字号）

| 样式名 | 字号(px) | 行高(px/倍数) | 字重 | 字体角色 | 用途映射 |
|---|---|---|---|---|---|
| text/caption/12 | 12 | 18 / 1.5 | Regular | Inter + Source Han Sans SC | 辅助文字 |
| text/body/14 | 14 | 21 / 1.5 | Regular | Inter + Source Han Sans SC | 次要正文/按钮/链接 |
| text/body/16 | 16 | 24 / 1.5 | Regular | Inter + Source Han Sans SC | 正文 |
| text/body/18 | 18 | 27 / 1.5 | Regular | Inter + Source Han Sans SC | 强调正文 |
| text/heading/h4 | 20 | 28 / 1.4 | Medium | Inter + Source Han Sans SC | 标题 H4 |
| text/heading/h3 | 24 | 34 / 1.417 | Medium | Inter + Source Han Sans SC | 标题 H3 |
| text/heading/h2 | 28 | 36 / 1.286 | Medium | Inter + Source Han Sans SC | 标题 H2 |
| text/heading/h1 | 32 | 40 / 1.25 | Bold | Inter + Source Han Sans SC | 标题 H1 |
| text/number/40 | 40 | 48 / 1.2 | Bold | JetBrains Mono | 大数字 |
| text/number/48 | 48 | 58 / 1.208 | Bold | JetBrains Mono | 大数字 |
| text/code/14 | 14 | 21 / 1.5 | Regular | JetBrains Mono | 代码与等宽数字 |
| text/code/16 | 16 | 24 / 1.5 | Regular | JetBrains Mono | 代码与等宽数字 |
| text/button/14 | 14 | 21 / 1.5 | Medium | Inter + Source Han Sans SC | 按钮文字 |
| text/button/16 | 16 | 24 / 1.5 | Medium | Inter + Source Han Sans SC | 按钮文字 |
| text/link/14 | 14 | 21 / 1.5 | Medium | Inter + Source Han Sans SC | 链接文字 |
| text/link/16 | 16 | 24 / 1.5 | Medium | Inter + Source Han Sans SC | 链接文字 |
| text/strong/14 | 14 | 21 / 1.5 | Medium | Inter + Source Han Sans SC | 强调文字 |
| text/strong/16 | 16 | 24 / 1.5 | Medium | Inter + Source Han Sans SC | 强调文字 |

## 导入 Figma（页面「07 字体」）

1. 在 Figma 安装 Tokens Studio 插件，新建文件后创建页面并命名为「07 字体」。
2. 插件内 Import → 选择本仓库 tokens/text_styles.tokens.json，样式将按 text/类别/字号 命名写入。
3. fontFamily 中的 Inter / Source Han Sans SC / JetBrains Mono 需先在本机或团队字体库安装（授权见 fonts/sources.md）。
4. tokens 文件为样式的机器可读正源；Figma 内新建/修改样式时同步回写本文件，避免样式漂移（DRIFT）。

命名正则：^text/[a-z]+/[a-z0-9]+$；样式与字号阶梯一一对应，孤儿样式（不在本清单）视为漂移，校验拒绝。