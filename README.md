# 品牌字体规范：中西文字体选型、字号阶梯与文字样式

品牌字体规范交付包（业务蓝图设计交付）。全部内容为虚构平台设计规范，不含任何真实个人或企业信息。

## 交付物清单

| 文件 | 说明 |
|---|---|
| `fonts/licenses/` | 3 款字体的授权文件原文（SIL OFL 1.1）：Source Han Sans SC、Inter、JetBrains Mono |
| `fonts/fonts.json`、`fonts/sources.md` | 授权元数据（commercial_use / web_embed / software_embed）与官方来源地址 |
| `tokens/fallback_stacks.json` | 三套系统回退字体栈（Windows / macOS / 移动端） |
| `tables/type_scale.md` `.csv` `.json` | 字号阶梯表：10 级，px + pt 双套，每级用途/行高（倍数与像素）/字重 |
| `tokens/text_styles.tokens.json` | 18 个文字样式的机器可读正源（Tokens Studio / W3C design tokens 格式） |
| `Brand Typography Spec.fig` | **真实 Figma 文件**（Figma Desktop 直接打开）：页面「07 字体」+ 18 个原生文字样式（text/类别/字号 命名）+ 字号阶梯/混排正误/回退栈/排版禁忌四个示例帧 + Build Report 页 |
| `verification/` | .fig 校验记录（fig_check.json）+ 插件运行报告截图（FINAL done, errors=0 逐字）+ 文件缩略图 |
| `tables/text_styles.md` | 样式清单（命名约定 text/类别/字号）与 Figma 导入指引 |
| `pages/mixed_rules.md` `.json` | 混排规则正误对照（7 条，每条含正例/错例/说明） |
| `pages/typography_taboos.md` | 排版禁忌（拉伸字体、中文斜体、低于最小字号、大段反白小字） |
| `typography_spec.pdf` | 规范页 PDF 导出（选型/回退栈/阶梯/样式/混排/禁忌全量） |
| `typography_spec.py` `gen_tables.py` `gen_pdf.py` | 单一数据源与生成器（重新生成全部 md/csv/json/tokens/pdf） |
| `tests/test_verify.py` `tests/checker.py` | 验收校验测试（机制级断言） |

## 核心结论

1. **字体选型（3 款，全部 SIL OFL 1.1）**：中文黑体 Source Han Sans SC、西文无衬线 Inter、数字与代码等宽 JetBrains Mono。三份授权原文随库交付，均允许免费商用、网页嵌入（@font-face）与软件内嵌；授权不明的字体 fail-closed 拒绝进入选型。
2. **字号阶梯（10 级）**：12/14/16/18/20/24/28/32/40/48 px，pt = px × 0.75（96dpi），对应 9/10.5/12/13.5/15/18/21/24/30/36 pt；每级注明用途（辅助文字、正文、标题 H1–H4、大数字）、行高（倍数与像素）与可用字重（常规/中等/粗体）；正文 16px 行高 1.5（24px）。
3. **文字样式（18 个 ≥16）**：命名符合 text/类别/字号 约定（text/body/14、text/heading/h1、text/caption/12 等），每个样式含 fontFamily、fontSize、lineHeight、fontWeight、letterSpacing；tokens JSON 可经 Tokens Studio 插件导入 Figma 页面「07 字体」。
4. **混排规则（7 条 ≥5）**：中西文间空格、中文与数字间空格、数字与单位不空格、全角/半角标点分场景、基线对齐、表格 tabular-nums、全角省略号与破折号——每条附正例/错例对照。
5. **排版禁忌**：禁拉伸字体、禁中文斜体、最小字号 12px（印刷 6pt）、禁大段反白小字。

## 运行与测试方法

环境：Python 3.11+，依赖 fpdf2、pytest。

```bash
python gen_tables.py   # 重新生成 md/csv/json/tokens
python gen_pdf.py      # 重新导出规范页 PDF
pytest -v              # 验收校验（解析真实交付文件，全断言）
```

## Figma 对接点

- **真实 Figma 交付**：Brand Typography Spec.fig 由 fig_build 开发插件在 Figma Desktop 内运行生成（插件源码 tools 同源 gen_figma_plugin.py，数据内嵌自 typography_spec.py）；插件运行报告逐字见 verification/figma_build_report_screenshot.png（FINAL done, errors=0）与 Build Report 页。
- **机器可读正源**：tokens/text_styles.tokens.json 与 .fig 内 18 个样式一一对应；Figma 侧修改样式时同步回写 tokens，避免漂移（DRIFT）。
- 字体文件需先安装 Inter / Source Han Sans SC / JetBrains Mono（官方下载地址见 fonts/sources.md）。

## 验证说明

pytest 全部断言基于对真实交付文件的解析：授权原文含 SIL OFL 1.1 标记、样式命名正则匹配、pt=px×0.75 换算核对、每条混排规则正误对非空、禁忌四条逐字存在。
