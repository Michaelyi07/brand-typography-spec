# 字体授权与官方来源

| 角色 | 字体族 | 授权 | 授权原文（本仓库） | 官方来源 |
|---|---|---|---|---|
| 中文黑体 | Source Han Sans SC | SIL OFL 1.1 | fonts/licenses/SOURCE_HAN_SANS-License.txt | https://github.com/adobe-fonts/source-han-sans |
| 西文无衬线 | Inter | SIL OFL 1.1 | fonts/licenses/INTER-License.txt | https://github.com/rsms/inter |
| 数字与代码等宽 | JetBrains Mono | SIL OFL 1.1 | fonts/licenses/JETBRAINS_MONO-OFL.txt | https://github.com/JetBrains/JetBrainsMono |

- 三份授权文件均为各字体官方仓库随库分发的授权原文（下载于官方 GitHub 仓库，2026-12-06）。
- SIL OFL 1.1 明确允许：任何用途的免费商用（含商业产品内嵌）、网页嵌入（@font-face / webfont）、软件打包内嵌；唯一核心约束是保留字体名与许可证随字体分发（Reserved Font Name 条款见各原文）。
- 选用原则（fail-closed）：仅接受授权明确的开源许可证（OFL 1.1 / Apache 2.0 / MIT 字体子集）；授权不明、需付费或仅限个人使用的字体一律不进入选型清单。

### 授权文本官方直链（与本地 fonts/licenses/ 文件逐字同源）

- SIL OFL 1.1 许可证官方站点：https://openfontlicense.org/
- Source Han Sans SC：https://github.com/adobe-fonts/source-han-sans/blob/release/LICENSE.txt
- Inter：https://github.com/rsms/inter/blob/master/LICENSE.txt
- JetBrains Mono：https://github.com/JetBrains/JetBrainsMono/blob/master/OFL.txt

### 版本闸

授权版本精确为 SIL OFL 1.1；其他版本（如 OFL 2.0 草案）或授权不明的字体一律 fail-closed 拒绝（tests/checker.py::validate_font_entry 精确比对，不做子串匹配）。
