# -*- coding: utf-8 -*-
"""checker.py — 样式命名与授权 fail-closed 校验。"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
NAME_RE = re.compile(r"^text/[a-z]+/[a-z0-9]+$")

def load_styles():
    tok = json.loads((ROOT / "tokens" / "text_styles.tokens.json").read_text(encoding="utf-8"))
    return tok["textStyle"]

def validate_style_names(styles):
    """样式命名必须匹配 ^text/[a-z]+/[a-z0-9]+$；孤儿/漂移 fail-closed。"""
    errors = []
    for name in styles:
        if not NAME_RE.match(name):
            errors.append(f"样式命名不符合约定：{name}")
    return errors

def validate_font_entry(entry):
    """字体授权条目 fail-closed：授权版本精确为 SIL OFL 1.1、商用/网页/软件嵌入全为真。"""
    errors = []
    license_normalized = " ".join(str(entry.get("license", "")).split()).upper()
    if license_normalized != "SIL OFL 1.1":
        errors.append(f"{entry.get('family')} 授权非精确 SIL OFL 1.1：{entry.get('license')}")
    for k in ("commercial_use", "web_embed", "software_embed"):
        if entry.get(k) is not True:
            errors.append(f"{entry.get('family')} 的 {k} 不为 true（fail-closed 拒绝）")
    if not entry.get("license_file") or not entry.get("official_source"):
        errors.append(f"{entry.get('family')} 缺授权原文文件或官方来源")
    src = str(entry.get("license_text_source", ""))
    if not src.startswith("https://"):
        errors.append(f"{entry.get('family')} 缺授权文本官方直链（license_text_source）")
    return errors
