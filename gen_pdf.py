# -*- coding: utf-8 -*-
"""gen_pdf.py — 规范页 PDF 导出（fpdf2，微软雅黑中文渲染；内容与 md/json 同源 typography_spec）。"""
from pathlib import Path
from fpdf import FPDF
import typography_spec as ts

ROOT = Path(__file__).parent
FONT = "C:/Windows/Fonts/msyh.ttc"

def main():
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.add_font("msyh", "", FONT)
    pdf.add_font("msyh", "B", "C:/Windows/Fonts/msyhbd.ttc")
    pdf.set_title(ts.TITLE)

    pdf.add_page()
    pdf.set_font("msyh", "B", 16)
    pdf.cell(0, 10, ts.TITLE, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("msyh", "", 9)
    pdf.set_text_color(120, 120, 120)
    pdf.cell(0, 6, "Typography specification - fictional business blueprint deliverable (no real personal or enterprise data)", new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(0, 0, 0)
    pdf.ln(2)

    # 一、字体选型
    pdf.set_font("msyh", "B", 12)
    pdf.cell(0, 8, "一、字体选型（均 SIL OFL 1.1，允许商用 / 网页嵌入 / 软件内嵌）", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("msyh", "", 10)
    for f in [
        ("中文黑体", "Source Han Sans SC", "https://github.com/adobe-fonts/source-han-sans"),
        ("西文无衬线", "Inter", "https://github.com/rsms/inter"),
        ("数字与代码等宽", "JetBrains Mono", "https://github.com/JetBrains/JetBrainsMono"),
    ]:
        pdf.cell(0, 6, f"{f[0]}：{f[1]}（授权原文见 fonts/licenses/，来源 {f[2]}）", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    # 二、系统回退字体栈
    pdf.set_font("msyh", "B", 12)
    pdf.cell(0, 8, "二、系统回退字体栈（三套）", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("msyh", "", 10)
    stacks = [
        "Windows：Inter, \"Source Han Sans SC\", \"Microsoft YaHei\", \"Segoe UI\", sans-serif",
        "macOS：Inter, \"Source Han Sans SC\", \"PingFang SC\", \"Helvetica Neue\", sans-serif",
        "移动端（iOS / Android / HarmonyOS）：Inter, \"Source Han Sans SC\", \"PingFang SC\", \"MiSans\", \"HarmonyOS Sans SC\", \"Roboto\", sans-serif",
    ]
    for s in stacks:
        pdf.multi_cell(0, 6, s, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    # 三、字号阶梯
    pdf.set_font("msyh", "B", 12)
    pdf.cell(0, 8, "三、字号阶梯（px / pt 双套，96dpi：pt = px × 0.75）", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("msyh", "", 9)
    cols = [(14, "px"), (14, "pt"), (30, "用途"), (26, "行高倍"), (26, "行高px"), (44, "字重")]
    pdf.set_fill_color(51, 63, 80)
    pdf.set_text_color(255, 255, 255)
    for w, h in cols:
        pdf.cell(w, 7, h, border=1, fill=True)
    pdf.set_text_color(0, 0, 0)
    pdf.set_fill_color(240, 244, 248)
    for i, s in enumerate(ts.SCALE):
        row = [str(s["px"]), str(s["pt"]), s["usage"], str(s["lh_ratio"]), str(s["lh_px"]), " / ".join(s["weights"])]
        fill = i % 2 == 0
        for (w, _), v in zip(cols, row):
            pdf.cell(w, 7, v, border=1, fill=fill)
        pdf.ln()
    pdf.ln(3)

    # 四、文字样式（18 个）
    pdf.add_page()
    pdf.set_font("msyh", "B", 12)
    pdf.cell(0, 8, "四、文字样式（18 个，命名约定 text/类别/字号）", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("msyh", "", 9)
    cols = [(52, "样式名"), (20, "px"), (26, "行高px"), (26, "字重"), (40, "字体")]
    pdf.set_fill_color(51, 63, 80)
    pdf.set_text_color(255, 255, 255)
    for w, h in cols:
        pdf.cell(w, 7, h, border=1, fill=True)
    pdf.set_text_color(0, 0, 0)
    pdf.set_fill_color(240, 244, 248)
    for i, st in enumerate(ts.STYLES):
        row = [st["name"], str(st["size_px"]), str(st["lh_px"]), st["weight"],
               "Mono" if st["family_role"] == "mono" else "Inter+思源黑体"]
        fill = i % 2 == 0
        for (w, _), v in zip(cols, row):
            pdf.cell(w, 7, v, border=1, fill=fill)
        pdf.ln()
    pdf.ln(3)

    # 五、混排规则正误对照（独立起页，避免孤行）
    pdf.add_page()
    pdf.set_font("msyh", "B", 12)
    pdf.cell(0, 8, "五、混排规则（正误对照）", new_x="LMARGIN", new_y="NEXT")
    for r in ts.MIXED_RULES:
        pdf.set_font("msyh", "B", 10)
        pdf.multi_cell(0, 6, f"{r['id']} {r['rule']}", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("msyh", "", 9)
        pdf.multi_cell(0, 5.5, f"[正例] {r['correct']}", new_x="LMARGIN", new_y="NEXT")
        pdf.set_text_color(150, 40, 40)
        pdf.multi_cell(0, 5.5, f"[错例] {r['incorrect']}", new_x="LMARGIN", new_y="NEXT")
        pdf.set_text_color(0, 0, 0)
        pdf.ln(1.5)

    # 六、排版禁忌
    pdf.add_page()
    pdf.set_font("msyh", "B", 12)
    pdf.cell(0, 8, "六、排版禁忌", new_x="LMARGIN", new_y="NEXT")
    for t in ts.TABOOS:
        pdf.set_font("msyh", "B", 10)
        pdf.multi_cell(0, 6, f"{t['id']} {t['name']}", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("msyh", "", 9)
        pdf.multi_cell(0, 5.5, t["desc"], new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1)

    out = ROOT / "typography_spec.pdf"
    pdf.output(str(out))
    print(f"written {out} ({out.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
