# -*- coding: utf-8 -*-
"""test_verify.py — 品牌字体规范交付校验：解析真实产物（授权原文/tokens/json/pdf），全断言机制级。"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from checker import load_styles, validate_style_names, validate_font_entry  # noqa: E402

import typography_spec as ts  # noqa: E402


# ---------- AC1：交付 3 款字体的授权文件原文，授权条款允许商用与网页嵌入 ----------

def test_three_license_originals_present_and_ofl():
    files = sorted((ROOT / "fonts" / "licenses").iterdir())
    files = [f for f in files if not f.name.startswith(".")]
    assert len(files) == 3, f"授权原文应 3 份，实际 {len(files)}"
    for f in files:
        text = f.read_text(encoding="utf-8", errors="ignore").lower()
        assert "open font license" in text and "1.1" in text, f"{f.name} 缺 OFL 1.1 标记"
        assert len(text) > 3000, f"{f.name} 疑似非授权原文（过短）"


def test_fonts_json_all_fields_true_fail_closed():
    data = json.loads((ROOT / "fonts" / "fonts.json").read_text(encoding="utf-8"))
    assert data["policy"]["font_licenses_count"] == 3
    assert len(data["fonts"]) == 3
    for f in data["fonts"]:
        assert validate_font_entry(f) == [], f"字体授权条目校验失败：{validate_font_entry(f)}"
    roles = {f["role"] for f in data["fonts"]}
    assert roles == {"chinese_sans", "western_sans", "mono"}


def test_license_version_is_exactly_ofl_1_1_with_canonical_link():
    """授权版本精确 SIL OFL 1.1（防 OFL 2.0 等版本漂移），且授权文本官方直链存在。"""
    data = json.loads((ROOT / "fonts" / "fonts.json").read_text(encoding="utf-8"))
    for f in data["fonts"]:
        assert " ".join(f["license"].split()).upper() == "SIL OFL 1.1", f
        assert f["license_text_source"].startswith("https://github.com/"), f
    assert data["policy"]["license_canonical_source"] == "https://openfontlicense.org/"


def test_license_files_match_json_entries():
    data = json.loads((ROOT / "fonts" / "fonts.json").read_text(encoding="utf-8"))
    for f in data["fonts"]:
        p = ROOT / f["license_file"]
        assert p.exists(), f"授权原文缺失：{f['license_file']}"
        assert "open font license" in p.read_text(encoding="utf-8", errors="ignore").lower()


# ---------- AC2：Figma 文字样式不少于 16 个，命名符合 text/类别/字号 约定 ----------

def test_styles_at_least_16_and_naming_regex():
    styles = load_styles()
    assert len(styles) >= 16, f"文字样式 {len(styles)} < 16"
    assert validate_style_names(styles) == []
    # 每个样式五要素齐全
    for name, st in styles.items():
        v = st["value"]
        for k in ("fontFamily", "fontWeight", "fontSize", "lineHeight"):
            assert v.get(k), f"样式 {name} 缺 {k}"


def test_style_examples_from_order_exist():
    styles = load_styles()
    for name in ("text/body/14", "text/heading/h1", "text/caption/12"):
        assert name in styles, f"订单点名样式缺失：{name}"


def test_heading_styles_cover_h1_to_h4():
    styles = load_styles()
    for h in ("h1", "h2", "h3", "h4"):
        assert f"text/heading/{h}" in styles, f"缺标题样式 h{h}"


# ---------- AC3：字号阶梯表同时含像素与磅值两套，每级都有用途说明 ----------

def test_scale_10_levels_px_pt_usage():
    data = json.loads((ROOT / "tables" / "type_scale.json").read_text(encoding="utf-8"))
    levels = data["levels"]
    assert len(levels) == 10
    assert data["px_to_pt"] == 0.75
    assert [l["px"] for l in levels] == [12, 14, 16, 18, 20, 24, 28, 32, 40, 48]
    for l in levels:
        assert abs(l["pt"] - l["px"] * 0.75) < 1e-9, f"{l['px']}px 的 pt 换算不符"
        assert l["usage"].strip(), f"{l['px']}px 缺用途说明"
        assert l["lh_px"] > l["px"] and l["lh_ratio"] >= 1.2
        assert l["weights"], f"{l['px']}px 缺字重"
    body = next(l for l in levels if l["px"] == 16)
    assert body["lh_ratio"] >= 1.5, "正文 16px 行高须 >=1.5 倍"


def test_scale_md_contains_pt_column_and_usages():
    md = (ROOT / "tables" / "type_scale.md").read_text(encoding="utf-8")
    for l in ts.SCALE:
        assert f"| {l['px']} | {l['pt']} |" in md, f"md 缺 {l['px']}px 行"
        assert l["usage"] in md
    csv = (ROOT / "tables" / "type_scale.csv").read_text(encoding="utf-8")
    assert len(csv.strip().splitlines()) == 11  # 表头 + 10 级


# ---------- AC4：混排示例页至少包含 5 条规则的正误对照 ----------

def test_mixed_rules_at_least_5_with_pairs():
    data = json.loads((ROOT / "pages" / "mixed_rules.json").read_text(encoding="utf-8"))
    rules = data["rules"]
    assert len(rules) >= 5, f"混排规则 {len(rules)} < 5"
    for r in rules:
        assert r["correct"].strip() and r["incorrect"].strip(), f"{r['id']} 缺正例或错例"
        assert r["rule"].strip() and r["note"].strip()


def test_mixed_rules_md_renders_pairs():
    md = (ROOT / "pages" / "mixed_rules.md").read_text(encoding="utf-8")
    for r in ts.MIXED_RULES:
        assert r["id"] in md and "正例" in md and "错例" in md


# ---------- 范围句覆盖：回退栈 3 套 + 排版禁忌 ----------

def test_fallback_stacks_three_platforms():
    data = json.loads((ROOT / "tokens" / "fallback_stacks.json").read_text(encoding="utf-8"))
    platforms = {s["platform"] for s in data["stacks"]}
    assert len(data["stacks"]) == 3
    assert any("Windows" in p for p in platforms)
    assert any("macOS" in p for p in platforms)
    assert any("Mobile" in p or "移动端" in p for p in platforms)
    for s in data["stacks"]:
        assert "sans-serif" in s["stack"]


def test_taboos_four_verbatim_names():
    md = (ROOT / "pages" / "typography_taboos.md").read_text(encoding="utf-8")
    for t in ts.TABOOS:
        assert t["name"] in md, f"禁忌缺：{t['name']}"
    assert "12px" in md and "6pt" in md


# ---------- 交付物完整性与 PDF ----------

def test_pdf_export_exists():
    p = ROOT / "typography_spec.pdf"
    assert p.exists() and p.stat().st_size > 20000
    assert p.read_bytes()[:5] == b"%PDF-"


def test_figma_source_file_valid():
    """.fig 主交付物：ZIP 容器 + fig-kiwi 画布 + meta + 缩略图；报告截图留痕。"""
    import zipfile
    p = ROOT / "Brand Typography Spec.fig"
    assert p.exists() and p.stat().st_size > 100000
    assert p.read_bytes()[:2] == b"PK"
    z = zipfile.ZipFile(p)
    names = z.namelist()
    assert any(n.endswith("canvas.fig") for n in names)
    canvas = z.read([n for n in names if n.endswith("canvas.fig")][0])
    assert canvas[:8] == b"fig-kiwi"
    meta = json.loads(z.read("meta.json"))
    assert meta["exported_at"].startswith("2026-12-06")
    shot = ROOT / "verification" / "figma_build_report_screenshot.png"
    assert shot.exists() and shot.stat().st_size > 20000
    for i in (1, 2):
        sp = ROOT / "verification" / f"figma_styles_panel_screenshot_{i}.png"
        assert sp.exists() and sp.stat().st_size > 20000, f"Styles 面板截图缺失：{sp.name}"
    check = json.loads((ROOT / "verification" / "fig_check.json").read_text(encoding="utf-8"))
    assert "FINAL done, errors=0" in " ".join(check["screenshot_report_lines"])


def test_deliverable_files_present():
    for rel in ("Brand Typography Spec.fig",
                "fonts/fonts.json", "fonts/sources.md", "tokens/text_styles.tokens.json",
                "tokens/fallback_stacks.json", "tables/type_scale.md", "tables/type_scale.csv",
                "tables/type_scale.json", "tables/text_styles.md", "pages/mixed_rules.md",
                "pages/mixed_rules.json", "pages/typography_taboos.md", "typography_spec.pdf",
                "README.md", "fonts/licenses/SOURCE_HAN_SANS-License.txt",
                "fonts/licenses/INTER-License.txt", "fonts/licenses/JETBRAINS_MONO-OFL.txt"):
        p = ROOT / rel
        assert p.exists() and p.stat().st_size > 0, f"交付物缺失或为空：{rel}"


def test_order_terms_verbatim_in_docs():
    """术语逐字核对：订单原词出现在对应文档（07 字体 / 辅助文字 / 大数字 / H1–H4）。"""
    assert "07 字体" in (ROOT / "tables" / "text_styles.md").read_text(encoding="utf-8")
    scale_md = (ROOT / "tables" / "type_scale.md").read_text(encoding="utf-8")
    for term in ("辅助文字", "正文", "大数字", "H1", "H4"):
        assert term in scale_md, f"阶梯表缺订单原词：{term}"
