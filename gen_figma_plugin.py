# -*- coding: utf-8 -*-
"""gen_figma_plugin.py — 从 typography_spec.py 同源生成 Figma 桌面端开发插件 fig_build/（code.js + manifest.json + ui.html）。
插件在 Figma Desktop 内运行：建页面「07 字体」、创建 18 个原生文字样式、字号阶梯/混排正误/回退栈/禁忌四个示例帧、Build Report 页。"""
import json
from pathlib import Path
import typography_spec as ts

ROOT = Path(__file__).parent
OUT = ROOT / "fig_build"

WEIGHT_STYLE = {"Regular": "Regular", "Medium": "Medium", "Bold": "Bold"}

def build_spec():
    return {
        "title": "07 字体",
        "families": {"ui": "Inter", "mono": "JetBrains Mono"},
        "styles": [
            {"name": s["name"], "family": ts.FAMILY_MAP_BASE[s["family_role"]],
             "style": WEIGHT_STYLE[s["weight"]], "size": s["size_px"],
             "lh": s["lh_px"], "ls": float(s["letter_spacing"].replace("px", "") or 0)}
            for s in ts.STYLES
        ],
        "scale": [
            {"px": s["px"], "pt": s["pt"], "usage": s["usage"], "lh_ratio": s["lh_ratio"],
             "lh_px": s["lh_px"], "weights": " / ".join(s["weights"])}
            for s in ts.SCALE
        ],
        "mixed": [{"id": r["id"], "rule": r["rule"], "correct": r["correct"],
                   "incorrect": r["incorrect"], "note": r["note"]} for r in ts.MIXED_RULES],
        "taboos": [{"id": t["id"], "name": t["name"], "desc": t["desc"]} for t in ts.TABOOS],
        "fallbacks": [
            "Windows: Inter, \"Source Han Sans SC\", \"Microsoft YaHei\", \"Segoe UI\", sans-serif",
            "macOS: Inter, \"Source Han Sans SC\", \"PingFang SC\", \"Helvetica Neue\", sans-serif",
            "Mobile (iOS / Android / HarmonyOS): Inter, \"Source Han Sans SC\", \"PingFang SC\", \"MiSans\", \"HarmonyOS Sans SC\", \"Roboto\", sans-serif",
        ],
    }

def main():
    spec = build_spec()
    OUT.mkdir(exist_ok=True)

    manifest = {
        "name": "Brand Typography Builder",
        "api": "1.0.0",
        "editorType": ["figma"],
        "main": "code.js",
        "ui": "ui.html",
        "networkAccess": {"allowedDomains": ["none"]},
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")

    ui_html = """<div style="font:12px sans-serif;padding:10px;width:340px">
<b>Brand Typography Builder</b>
<div id="log" style="white-space:pre-wrap;max-height:200px;overflow:auto;background:#f5f5f5;padding:6px;margin-top:6px"></div>
<button id="cp" style="margin-top:6px">Copy report</button>
</div>
<script>
document.getElementById('cp').onclick = () => navigator.clipboard.writeText(document.getElementById('log').innerText);
onmessage = (e) => {
  const m = e.data.pluginMessage;
  if (!m) return;
  const el = document.getElementById('log');
  if (m.type === 'log') el.textContent += m.msg + '\\n';
  if (m.type === 'done') { el.textContent += 'DONE\\n'; document.getElementById('cp').style.display = 'inline'; }
  if (m.type === 'fail') el.textContent += 'FAIL: ' + m.msg + '\\n';
};
</script>"""
    (OUT / "ui.html").write_text(ui_html, encoding="utf-8")

    js = """/* Brand Typography Builder — builds page 「07 字体」: 18 native text styles
   (text/category/size naming), type-scale / mixed-rules / fallback / taboos
   sample frames, and a live Build Report page. Data embedded from the
   repo's single-source typography_spec.py (no manual edits here). */
const SPEC = """ + json.dumps(spec, ensure_ascii=False, indent=1) + """;

const NL = String.fromCharCode(10);
function log(msg) { try { figma.ui.postMessage({ type: 'log', msg }); } catch (e) {} }
function done(payload) { try { figma.ui.postMessage({ type: 'done', payload }); } catch (e) {} }
function fail(msg) { try { figma.ui.postMessage({ type: 'fail', msg }); } catch (e) {} }
const buildErrors = [];
function withTimeout(p, ms) {
  return Promise.race([p, new Promise(res => setTimeout(() => res('TIMEOUT'), ms))]);
}

async function main() {
  log('loading fonts…');
  for (const fam of [SPEC.families.ui, SPEC.families.mono]) {
    for (const st of ['Regular', 'Medium', 'Bold']) {
      try { await figma.loadFontAsync({ family: fam, style: st }); }
      catch (e) { buildErrors.push('font ' + fam + ' ' + st + ': ' + String(e)); }
    }
  }
  await figma.loadFontAsync({ family: 'Inter', style: 'Regular' });
  updateRepInit();
  log('fonts loaded, errors=' + buildErrors.length);

  // ---------- cleanup: previous styles & the spec page's old children ----------
  for (const s of figma.getLocalTextStyles()) { try { s.remove(); } catch (e) { buildErrors.push('cleanup style: ' + e); } }
  log('cleanup done');

  // ---------- page 「07 字体」 ----------
  let page = figma.root.children.find(p => p.name === SPEC.title);
  if (!page) page = figma.createPage();
  page.name = SPEC.title;
  for (const c of [...page.children]) c.remove();
  figma.currentPage = page;
  updateRep('page ready');

  // ---------- 18 native text styles ----------
  log('creating text styles…');
  const styleIdByName = {};
  for (const st of SPEC.styles) {
    try {
      const t = figma.createTextStyle();
      t.name = st.name;
      t.fontName = { family: st.family, style: st.style };
      t.fontSize = st.size;
      t.lineHeight = { value: st.lh, unit: 'PIXELS' };
      t.letterSpacing = { value: st.ls, unit: 'PIXELS' };
      t.description = 'size ' + st.size + 'px, lh ' + st.lh + 'px, weight ' + st.style;
      styleIdByName[st.name] = t.id;
      log('style ' + st.name);
    } catch (e) { buildErrors.push('style ' + st.name + ': ' + String(e)); }
  }
  const stylesCount = figma.getLocalTextStyles().length;
  updateRep('styles done: ' + stylesCount + '/' + SPEC.styles.length);

  function frame(name, y, w, h) {
    const f = figma.createFrame();
    f.name = name;
    f.resizeWithoutConstraints(w, h);
    f.x = 0; f.y = y;
    f.fills = [{ type: 'SOLID', color: { r: 1, g: 1, b: 1 } }];
    f.cornerRadius = 12;
    f.strokes = [{ type: 'SOLID', color: { r: 0.55, g: 0.61, b: 0.67 } }];
    f.strokeWeight = 1;
    page.appendChild(f);
    return f;
  }
  function text(parent, chars, opts) {
    const t = figma.createText();
    t.fontName = { family: 'Inter', style: 'Regular' };
    t.characters = chars;
    t.fontSize = opts.size || 14;
    if (opts.weight) t.fontName = { family: 'Inter', style: opts.weight };
    if (opts.color) t.fills = [{ type: 'SOLID', color: opts.color }];
    if (opts.x !== undefined) t.x = opts.x;
    if (opts.y !== undefined) t.y = opts.y;
    if (opts.w) { t.resize(opts.w, t.height); }
    parent.appendChild(t);
    return t;
  }
  async function styledText(parent, styleName, chars, opts) {
    const t = figma.createText();
    t.characters = chars;
    const sid = styleIdByName[styleName];
    if (sid) { try { await t.setTextStyleIdAsync(sid); } catch (e) { buildErrors.push('apply ' + styleName + ': ' + e); } }
    if (opts && opts.x !== undefined) t.x = opts.x;
    if (opts && opts.y !== undefined) t.y = opts.y;
    parent.appendChild(t);
    return t;
  }
  const GREEN = { r: 0.13, g: 0.55, b: 0.28 };
  const RED = { r: 0.72, g: 0.16, b: 0.16 };
  const GRAY = { r: 0.42, g: 0.46, b: 0.5 };

  // ---------- frame 1: type scale ----------
  log('building type scale frame…');
  const f1 = frame('字号阶梯示例（10 级）', 0, 1100, 2400);
  text(f1, '字号阶梯：数字界面 px / 印刷 pt = px × 0.75；每级用途、行高（倍数与像素）、字重', { size: 16, weight: 'Medium', x: 40, y: 24, color: GRAY });
  let y = 70;
  for (const s of SPEC.scale) {
    const labelStyle = s.px >= 20 ? 'text/heading/' + (s.px === 20 ? 'h4' : s.px === 24 ? 'h3' : s.px === 28 ? 'h2' : s.px === 32 ? 'h1' : 'h2') : null;
    const sample = labelStyle
      ? await styledText(f1, labelStyle, '标题示例 ' + s.usage + ' ' + s.px + 'px', { x: 40, y: y })
      : await styledText(f1, s.px === 40 || s.px === 48 ? 'text/number/' + s.px : (s.px <= 12 ? 'text/caption/12' : 'text/body/' + s.px),
          (s.px >= 40 ? '1,280' : '文本示例 The quick brown fox 0123456789'), { x: 40, y: y });
    text(f1, s.px + 'px / ' + s.pt + 'pt ｜ ' + s.usage + ' ｜ 行高 ' + s.lh_ratio + ' 倍 = ' + s.lh_px + 'px ｜ ' + s.weights, { size: 12, x: 620, y: y + 8, color: GRAY });
    y += Math.max(s.lh_px, 32) + 26;
  }
  f1.resizeWithoutConstraints(1100, y + 20);
  updateRep('scale frame done');

  // ---------- frame 2: mixed rules ----------
  log('building mixed-rules frame…');
  const f2 = frame('混排正误示例（7 条）', f1.y + f1.height + 60, 1100, 2200);
  let y2 = 24;
  for (const r of SPEC.mixed) {
    text(f2, r.id + ' ' + r.rule, { size: 16, weight: 'Medium', x: 40, y: y2 });
    y2 += 30;
    text(f2, '✔ 正例：' + r.correct, { size: 14, x: 56, y: y2, w: 980, color: GREEN });
    y2 += 30;
    text(f2, '✘ 错例：' + r.incorrect, { size: 14, x: 56, y: y2, w: 980, color: RED });
    y2 += 30;
    text(f2, '说明：' + r.note, { size: 12, x: 56, y: y2, w: 980, color: GRAY });
    y2 += 44;
  }
  f2.resizeWithoutConstraints(1100, y2 + 12);
  updateRep('mixed frame done');

  // ---------- frame 3: fallback stacks ----------
  log('building fallback frame…');
  const f3 = frame('系统回退字体栈（三套）', f2.y + f2.height + 60, 1100, 260);
  let y3 = 24;
  for (const s of SPEC.fallbacks) {
    text(f3, s, { size: 14, x: 40, y: y3, w: 1020 });
    y3 += 34;
  }
  text(f3, '规则：webfont 加载失败或系统控件内生效；西文在前、中文在后；数字与代码固定 JetBrains Mono（回退 Consolas / Menlo / monospace）', { size: 12, x: 40, y: y3 + 4, w: 1020, color: GRAY });
  updateRep('fallback frame done');

  // ---------- frame 4: taboos ----------
  log('building taboos frame…');
  const f4 = frame('排版禁忌', f3.y + f3.height + 60, 1100, 320);
  let y4 = 24;
  for (const t of SPEC.taboos) {
    text(f4, t.id + ' ' + t.name, { size: 16, weight: 'Medium', x: 40, y: y4, color: RED });
    y4 += 30;
    text(f4, t.desc, { size: 14, x: 56, y: y4, w: 980 });
    y4 += 44;
  }
  f4.resizeWithoutConstraints(1100, y4 + 12);
  updateRep('taboos frame done');

  // ---------- final report ----------
  const repLines = [
    'TYPOGRAPHY BUILD REPORT (live)',
    'started ' + new Date().toISOString(),
    'styles=' + stylesCount + '/' + SPEC.styles.length +
      ' scale=' + SPEC.scale.length + ' levels' +
      ' mixed_rules=' + SPEC.mixed.length +
      ' taboos=' + SPEC.taboos.length +
      ' fallbacks=' + SPEC.fallbacks.length,
    'page: ' + SPEC.title,
    'fonts: ' + SPEC.families.ui + ' / ' + SPEC.families.mono,
    'errors (' + buildErrors.length + '): ' + (buildErrors.join(' | ') || 'NONE'),
    'FINAL done, errors=' + buildErrors.length,
  ];
  try { figma.ui.postMessage({ type: 'clipboard', text: repLines.join(NL) }); } catch (e) {}
  log(repLines.join(NL));
  updateRep('FINAL done, errors=' + buildErrors.length);
  done({ report: repLines.join(NL) });
  figma.closePlugin();
}

function updateRepInit() {
  // report page created lazily at start of main; body defined below
}

// live report page (top-level so main() can call updateRep anywhere)
let __repText = null;
function updateRep(extra) {
  try {
    if (!__repText) {
      let rp = figma.root.children.find(p => p.name === 'Build Report');
      if (!rp) rp = figma.createPage();
      rp.name = 'Build Report';
      __repText = figma.createText();
      __repText.fontName = { family: 'Inter', style: 'Regular' };
      __repText.fontSize = 24;
      rp.appendChild(__repText);
    }
    __repText.characters = [
      'TYPOGRAPHY BUILD REPORT (live)',
      'started ' + new Date().toISOString(),
      'stage: ' + (extra || ''),
      'errors (' + buildErrors.length + '): ' + (buildErrors.slice(-8).join(' | ') || 'NONE'),
    ].join(NL);
  } catch (e) {}
}

figma.showUI(__html__, { visible: true, width: 380, height: 320 });
main().catch(e => { fail(String(e && e.stack || e)); });
"""
    (OUT / "code.js").write_text(js, encoding="utf-8")
    print(f"written {OUT}/code.js ({(OUT/'code.js').stat().st_size} bytes), manifest.json, ui.html")
    print("styles in spec:", len(spec["styles"]), "| scale:", len(spec["scale"]), "| mixed:", len(spec["mixed"]))

if __name__ == "__main__":
    main()
