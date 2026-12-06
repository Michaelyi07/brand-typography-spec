# -*- coding: utf-8 -*-
"""gen_tables.py — 生成字号阶梯表（md/csv/json）、文字样式清单与 Tokens Studio JSON、混排/禁忌 md。"""
import json
from pathlib import Path
import typography_spec as ts

ROOT = Path(__file__).parent

def gen_scale():
    lines = [
        "# 字号阶梯表（数字界面 px / 印刷 pt 双套）",
        "",
        "px 与 pt 换算：96dpi 下 1px = 0.75pt，即 pt = px × 0.75。",
        "",
        "| 字号(px) | 字号(pt) | 用途 | 行高(倍数) | 行高(px) | 可用字重 |",
        "|---|---|---|---|---|---|",
    ]
    for s in ts.SCALE:
        lines.append(f"| {s['px']} | {s['pt']} | {s['usage']} | {s['lh_ratio']} | {s['lh_px']} | {' / '.join(s['weights'])} |")
    lines += [
        "",
        "- 正文级（14–18px）行高不低于 1.5 倍；标题级 1.25–1.4 倍；大数字 1.2 倍。",
        "- 字重枚举：常规（Regular 400）、中等（Medium 500）、粗体（Bold 700）。",
        "- 数字与代码场景固定使用 JetBrains Mono（等宽），表格数据列开启 tabular-nums。",
    ]
    (ROOT / "tables" / "type_scale.md").write_text("\n".join(lines), encoding="utf-8")

    csv = ["px,pt,usage,line_height_ratio,line_height_px,weights"]
    for s in ts.SCALE:
        csv.append(f"{s['px']},{s['pt']},{s['usage']},{s['lh_ratio']},{s['lh_px']},{'/'.join(s['weights'])}")
    (ROOT / "tables" / "type_scale.csv").write_text("\n".join(csv), encoding="utf-8")

    (ROOT / "tables" / "type_scale.json").write_text(
        json.dumps({"px_to_pt": ts.PX_TO_PT, "levels": ts.SCALE}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print("written tables/type_scale.md/.csv/.json")

def gen_tokens():
    tok = {
        "$schema": "https://design-tokens.github.io/community-group/format/",
        "fontFamily": {
            "sans": {"value": "Inter, \"Source Han Sans SC\", sans-serif", "type": "fontFamily"},
            "mono": {"value": "\"JetBrains Mono\", Consolas, Menlo, monospace", "type": "fontFamily"}
        },
        "textStyle": {}
    }
    for st in ts.STYLES:
        tok["textStyle"][st["name"]] = {
            "type": "typography",
            "value": {
                "fontFamily": "{fontFamily.mono}" if st["family_role"] == "mono" else "{fontFamily.sans}",
                "fontWeight": {"Regular": 400, "Medium": 500, "Bold": 700}[st["weight"]],
                "fontSize": f"{st['size_px']}px",
                "lineHeight": f"{st['lh_px']}px",
                "letterSpacing": st["letter_spacing"],
            },
            "description": f"weight={st['weight']}; resolved fontFamily: {ts.FAMILY_MAP[st['family_role']]}; Figma name: {st['name']}",
        }
    out = ROOT / "tokens" / "text_styles.tokens.json"
    out.write_text(json.dumps(tok, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"written {out}")

    lines = [
        "# 文字样式清单（18 个，命名约定 text/类别/字号）",
        "",
        "| 样式名 | 字号(px) | 行高(px/倍数) | 字重 | 字体角色 | 用途映射 |",
        "|---|---|---|---|---|---|",
    ]
    usage_by_px = {12: "辅助文字", 14: "次要正文/按钮/链接", 16: "正文", 18: "强调正文"}
    for st in ts.STYLES:
        if "heading" in st["name"]:
            usage = f"标题 {st['name'].split('/')[-1].upper()}"
        elif "number" in st["name"]:
            usage = "大数字"
        elif "code" in st["name"]:
            usage = "代码与等宽数字"
        elif "button" in st["name"]:
            usage = "按钮文字"
        elif "link" in st["name"]:
            usage = "链接文字"
        elif "strong" in st["name"]:
            usage = "强调文字"
        else:
            usage = usage_by_px.get(st["size_px"], "辅助文字")
        ratio = round(st["lh_px"] / st["size_px"], 3)
        lines.append(f"| {st['name']} | {st['size_px']} | {st['lh_px']} / {ratio} | {st['weight']} | "
                     f"{'JetBrains Mono' if st['family_role']=='mono' else 'Inter + Source Han Sans SC'} | {usage} |")
    lines += [
        "",
        "## 导入 Figma（页面「07 字体」）",
        "",
        "1. 在 Figma 安装 Tokens Studio 插件，新建文件后创建页面并命名为「07 字体」。",
        "2. 插件内 Import → 选择本仓库 tokens/text_styles.tokens.json，样式将按 text/类别/字号 命名写入。",
        "3. fontFamily 中的 Inter / Source Han Sans SC / JetBrains Mono 需先在本机或团队字体库安装（授权见 fonts/sources.md）。",
        "4. tokens 文件为样式的机器可读正源；Figma 内新建/修改样式时同步回写本文件，避免样式漂移（DRIFT）。",
        "",
        "命名正则：^text/[a-z]+/[a-z0-9]+$；样式与字号阶梯一一对应，孤儿样式（不在本清单）视为漂移，校验拒绝。",
    ]
    (ROOT / "tables" / "text_styles.md").write_text("\n".join(lines), encoding="utf-8")
    print("written tables/text_styles.md")

def gen_pages():
    lines = [
        "# 混排正误示例页",
        "",
        "每条规则给出正例（✔）与错例（✘）对照；规则适用范围：工作台、微信小程序会员端、官网、管理驾驶舱。",
        "",
    ]
    for r in ts.MIXED_RULES:
        lines += [f"## {r['id']} {r['rule']}",
                  f"- ✔ 正例：{r['correct']}",
                  f"- ✘ 错例：{r['incorrect']}",
                  f"- 说明：{r['note']}", ""]
    (ROOT / "pages" / "mixed_rules.md").write_text("\n".join(lines), encoding="utf-8")
    (ROOT / "pages" / "mixed_rules.json").write_text(
        json.dumps({"rules": ts.MIXED_RULES}, ensure_ascii=False, indent=1), encoding="utf-8")

    tl = ["# 排版禁忌", ""]
    for t in ts.TABOOS:
        tl += [f"## {t['id']} {t['name']}", t["desc"], ""]
    (ROOT / "pages" / "typography_taboos.md").write_text("\n".join(tl), encoding="utf-8")
    print("written pages/mixed_rules.md/.json, pages/typography_taboos.md")

if __name__ == "__main__":
    gen_scale()
    gen_tokens()
    gen_pages()
