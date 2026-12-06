# -*- coding: utf-8 -*-
"""
typography_spec.py — 品牌字体规范单一数据源。
阶梯表、文字样式 tokens、混排规则、禁忌、PDF 全部从本文件派生，保证口径一致。
全部内容为虚构平台的设计规范，不含任何真实个人或企业信息。
"""

# ---------- 字号阶梯（10 级，px；pt = px × 0.75 @96dpi） ----------
SCALE = [
    {"px": 12, "pt": 9,    "usage": "辅助文字",       "lh_ratio": 1.5,  "lh_px": 18, "weights": ["Regular"]},
    {"px": 14, "pt": 10.5, "usage": "次要正文",       "lh_ratio": 1.5,  "lh_px": 21, "weights": ["Regular", "Medium"]},
    {"px": 16, "pt": 12,   "usage": "正文",           "lh_ratio": 1.5,  "lh_px": 24, "weights": ["Regular", "Medium"]},
    {"px": 18, "pt": 13.5, "usage": "强调正文",       "lh_ratio": 1.5,  "lh_px": 27, "weights": ["Regular", "Medium"]},
    {"px": 20, "pt": 15,   "usage": "标题 H4",        "lh_ratio": 1.4,  "lh_px": 28, "weights": ["Medium", "Bold"]},
    {"px": 24, "pt": 18,   "usage": "标题 H3",        "lh_ratio": 1.4,  "lh_px": 34, "weights": ["Medium", "Bold"]},
    {"px": 28, "pt": 21,   "usage": "标题 H2",        "lh_ratio": 1.3,  "lh_px": 36, "weights": ["Medium", "Bold"]},
    {"px": 32, "pt": 24,   "usage": "标题 H1",        "lh_ratio": 1.25, "lh_px": 40, "weights": ["Medium", "Bold"]},
    {"px": 40, "pt": 30,   "usage": "大数字",         "lh_ratio": 1.2,  "lh_px": 48, "weights": ["Bold"]},
    {"px": 48, "pt": 36,   "usage": "大数字（展示位）", "lh_ratio": 1.2,  "lh_px": 58, "weights": ["Bold"]},
]

PX_TO_PT = 0.75  # 96dpi：1px = 0.75pt

# ---------- 文字样式（18 个 ≥16，命名 text/类别/字号） ----------
# fontFamily 角色映射：ui=Inter + Source Han Sans SC（界面西文/中文）、mono=JetBrains Mono
STYLES = [
    {"name": "text/caption/12", "family_role": "ui",    "size_px": 12, "lh_px": 18, "weight": "Regular", "letter_spacing": "0"},
    {"name": "text/body/14",    "family_role": "ui",    "size_px": 14, "lh_px": 21, "weight": "Regular", "letter_spacing": "0"},
    {"name": "text/body/16",    "family_role": "ui",    "size_px": 16, "lh_px": 24, "weight": "Regular", "letter_spacing": "0"},
    {"name": "text/body/18",    "family_role": "ui",    "size_px": 18, "lh_px": 27, "weight": "Regular", "letter_spacing": "0"},
    {"name": "text/heading/h4", "family_role": "ui",    "size_px": 20, "lh_px": 28, "weight": "Medium",  "letter_spacing": "0"},
    {"name": "text/heading/h3", "family_role": "ui",    "size_px": 24, "lh_px": 34, "weight": "Medium",  "letter_spacing": "0"},
    {"name": "text/heading/h2", "family_role": "ui",    "size_px": 28, "lh_px": 36, "weight": "Medium",  "letter_spacing": "0"},
    {"name": "text/heading/h1", "family_role": "ui",    "size_px": 32, "lh_px": 40, "weight": "Bold",    "letter_spacing": "0"},
    {"name": "text/number/40",  "family_role": "mono",  "size_px": 40, "lh_px": 48, "weight": "Bold",    "letter_spacing": "0"},
    {"name": "text/number/48",  "family_role": "mono",  "size_px": 48, "lh_px": 58, "weight": "Bold",    "letter_spacing": "0"},
    {"name": "text/code/14",    "family_role": "mono",  "size_px": 14, "lh_px": 21, "weight": "Regular", "letter_spacing": "0"},
    {"name": "text/code/16",    "family_role": "mono",  "size_px": 16, "lh_px": 24, "weight": "Regular", "letter_spacing": "0"},
    {"name": "text/button/14",  "family_role": "ui",    "size_px": 14, "lh_px": 21, "weight": "Medium",  "letter_spacing": "0.2px"},
    {"name": "text/button/16",  "family_role": "ui",    "size_px": 16, "lh_px": 24, "weight": "Medium",  "letter_spacing": "0.2px"},
    {"name": "text/link/14",    "family_role": "ui",    "size_px": 14, "lh_px": 21, "weight": "Medium",  "letter_spacing": "0"},
    {"name": "text/link/16",    "family_role": "ui",    "size_px": 16, "lh_px": 24, "weight": "Medium",  "letter_spacing": "0"},
    {"name": "text/strong/14",  "family_role": "ui",    "size_px": 14, "lh_px": 21, "weight": "Medium",  "letter_spacing": "0"},
    {"name": "text/strong/16",  "family_role": "ui",    "size_px": 16, "lh_px": 24, "weight": "Medium",  "letter_spacing": "0"},
]

FAMILY_MAP = {
    "ui":   "Inter, \"Source Han Sans SC\", sans-serif",
    "mono": "\"JetBrains Mono\", Consolas, Menlo, monospace",
}

# Figma 文字样式的 fontFamily 只接受单一字体族名（回退由 Figma 文本节点 fallback 处理）
FAMILY_MAP_BASE = {
    "ui": "Inter",
    "mono": "JetBrains Mono",
}

# ---------- 混排规则（7 条 ≥5，每条正误对照） ----------
MIXED_RULES = [
    {"id": "M1", "rule": "中文与西文之间加空格",
     "correct": "开通会员 Space 权益后，可预约会议室。",
     "incorrect": "开通会员Space权益后，可预约会议室。",
     "note": "中西文之间插入一个半角空格，避免字面粘连"},
    {"id": "M2", "rule": "中文与数字之间加空格",
     "correct": "园区现有约 100 家会员企业。",
     "incorrect": "园区现有约100家会员企业。",
     "note": "数字与中文之间加空格；编号类（如房间号 801 室）不加空格"},
    {"id": "M3", "rule": "数字与单位符号之间不加空格",
     "correct": "会议室面积 240㎡（最大容量 85%）。",
     "incorrect": "会议室面积 240 ㎡（最大容量 85 %）。",
     "note": "px、%、㎡、°等单位符号紧贴数字；复合单位（如 kg/㎡）同样紧贴"},
    {"id": "M4", "rule": "全角与半角标点分场景使用",
     "correct": "欢迎入驻，共享空间；营业时间为 9:00–21:00。",
     "incorrect": "欢迎入驻,共享空间;营业时间为 9：00–21：00。",
     "note": "中文语境用全角标点；代码、英文语境与时间/数字区间用半角"},
    {"id": "M5", "rule": "中西文混排基线对齐",
     "correct": "同一行内西文与中文以基线（baseline）对齐，禁用垂直居中强制对齐。",
     "incorrect": "西文以 visual center 对齐，导致与中文基线错位、字号显得偏大。",
     "note": "Figma 中保持默认 baseline 对齐；行内混排不做单独 vertical-align 调整"},
    {"id": "M6", "rule": "表格与数据列数字使用等宽数字（tabular-nums）",
     "correct": "对账表格：1,280 / 96 / 3,204（等宽数字列对齐）。",
     "incorrect": "对账表格用比例数字，1,280 / 96 / 3,204 上下错位。",
     "note": "JetBrains Mono 自带等宽数字；Inter 需开启 tnum 特性"},
    {"id": "M7", "rule": "省略号与破折号使用中文全角形式",
     "correct": "名额有限，先到先得……详情见入驻指南。",
     "incorrect": "名额有限，先到先得...详情见入驻指南 - 完。",
     "note": "中文语境用 …… 与 ——，不用西文三点省略号与短破折号"},
]

# ---------- 排版禁忌 ----------
TABOOS = [
    {"id": "T1", "name": "拉伸字体", "desc": "禁止水平/垂直拉伸或压缩字体（非等比缩放）；需要窄版效果时选用字体的 Condensed 变体或换字体。"},
    {"id": "T2", "name": "中文斜体", "desc": "禁止对中文使用斜体（italic/oblique）；强调用字重（Medium/Bold）或颜色替代。"},
    {"id": "T3", "name": "低于最小字号", "desc": "界面文字最小 12px（辅助文字级）；任何场景不得出现低于 12px 的正文文字；印刷场景最小 6pt。"},
    {"id": "T4", "name": "大段反白小字", "desc": "禁止深色背景上大段反白的小字号正文（≤14px）；反白仅限短标签/数字/按钮文字，且字重不低于 Medium。"},
]

TITLE = "品牌字体规范：中西文字体选型、字号阶梯与文字样式"
