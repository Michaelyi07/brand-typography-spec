/* Brand Typography Builder — builds page 「07 字体」: 18 native text styles
   (text/category/size naming), type-scale / mixed-rules / fallback / taboos
   sample frames, and a live Build Report page. Data embedded from the
   repo's single-source typography_spec.py (no manual edits here). */
const SPEC = {
 "title": "07 字体",
 "families": {
  "ui": "Inter",
  "mono": "JetBrains Mono"
 },
 "styles": [
  {
   "name": "text/caption/12",
   "family": "Inter",
   "style": "Regular",
   "size": 12,
   "lh": 18,
   "ls": 0.0
  },
  {
   "name": "text/body/14",
   "family": "Inter",
   "style": "Regular",
   "size": 14,
   "lh": 21,
   "ls": 0.0
  },
  {
   "name": "text/body/16",
   "family": "Inter",
   "style": "Regular",
   "size": 16,
   "lh": 24,
   "ls": 0.0
  },
  {
   "name": "text/body/18",
   "family": "Inter",
   "style": "Regular",
   "size": 18,
   "lh": 27,
   "ls": 0.0
  },
  {
   "name": "text/heading/h4",
   "family": "Inter",
   "style": "Medium",
   "size": 20,
   "lh": 28,
   "ls": 0.0
  },
  {
   "name": "text/heading/h3",
   "family": "Inter",
   "style": "Medium",
   "size": 24,
   "lh": 34,
   "ls": 0.0
  },
  {
   "name": "text/heading/h2",
   "family": "Inter",
   "style": "Medium",
   "size": 28,
   "lh": 36,
   "ls": 0.0
  },
  {
   "name": "text/heading/h1",
   "family": "Inter",
   "style": "Bold",
   "size": 32,
   "lh": 40,
   "ls": 0.0
  },
  {
   "name": "text/number/40",
   "family": "JetBrains Mono",
   "style": "Bold",
   "size": 40,
   "lh": 48,
   "ls": 0.0
  },
  {
   "name": "text/number/48",
   "family": "JetBrains Mono",
   "style": "Bold",
   "size": 48,
   "lh": 58,
   "ls": 0.0
  },
  {
   "name": "text/code/14",
   "family": "JetBrains Mono",
   "style": "Regular",
   "size": 14,
   "lh": 21,
   "ls": 0.0
  },
  {
   "name": "text/code/16",
   "family": "JetBrains Mono",
   "style": "Regular",
   "size": 16,
   "lh": 24,
   "ls": 0.0
  },
  {
   "name": "text/button/14",
   "family": "Inter",
   "style": "Medium",
   "size": 14,
   "lh": 21,
   "ls": 0.2
  },
  {
   "name": "text/button/16",
   "family": "Inter",
   "style": "Medium",
   "size": 16,
   "lh": 24,
   "ls": 0.2
  },
  {
   "name": "text/link/14",
   "family": "Inter",
   "style": "Medium",
   "size": 14,
   "lh": 21,
   "ls": 0.0
  },
  {
   "name": "text/link/16",
   "family": "Inter",
   "style": "Medium",
   "size": 16,
   "lh": 24,
   "ls": 0.0
  },
  {
   "name": "text/strong/14",
   "family": "Inter",
   "style": "Medium",
   "size": 14,
   "lh": 21,
   "ls": 0.0
  },
  {
   "name": "text/strong/16",
   "family": "Inter",
   "style": "Medium",
   "size": 16,
   "lh": 24,
   "ls": 0.0
  }
 ],
 "scale": [
  {
   "px": 12,
   "pt": 9,
   "usage": "辅助文字",
   "lh_ratio": 1.5,
   "lh_px": 18,
   "weights": "Regular"
  },
  {
   "px": 14,
   "pt": 10.5,
   "usage": "次要正文",
   "lh_ratio": 1.5,
   "lh_px": 21,
   "weights": "Regular / Medium"
  },
  {
   "px": 16,
   "pt": 12,
   "usage": "正文",
   "lh_ratio": 1.5,
   "lh_px": 24,
   "weights": "Regular / Medium"
  },
  {
   "px": 18,
   "pt": 13.5,
   "usage": "强调正文",
   "lh_ratio": 1.5,
   "lh_px": 27,
   "weights": "Regular / Medium"
  },
  {
   "px": 20,
   "pt": 15,
   "usage": "标题 H4",
   "lh_ratio": 1.4,
   "lh_px": 28,
   "weights": "Medium / Bold"
  },
  {
   "px": 24,
   "pt": 18,
   "usage": "标题 H3",
   "lh_ratio": 1.4,
   "lh_px": 34,
   "weights": "Medium / Bold"
  },
  {
   "px": 28,
   "pt": 21,
   "usage": "标题 H2",
   "lh_ratio": 1.3,
   "lh_px": 36,
   "weights": "Medium / Bold"
  },
  {
   "px": 32,
   "pt": 24,
   "usage": "标题 H1",
   "lh_ratio": 1.25,
   "lh_px": 40,
   "weights": "Medium / Bold"
  },
  {
   "px": 40,
   "pt": 30,
   "usage": "大数字",
   "lh_ratio": 1.2,
   "lh_px": 48,
   "weights": "Bold"
  },
  {
   "px": 48,
   "pt": 36,
   "usage": "大数字（展示位）",
   "lh_ratio": 1.2,
   "lh_px": 58,
   "weights": "Bold"
  }
 ],
 "mixed": [
  {
   "id": "M1",
   "rule": "中文与西文之间加空格",
   "correct": "开通会员 Space 权益后，可预约会议室。",
   "incorrect": "开通会员Space权益后，可预约会议室。",
   "note": "中西文之间插入一个半角空格，避免字面粘连"
  },
  {
   "id": "M2",
   "rule": "中文与数字之间加空格",
   "correct": "园区现有约 100 家会员企业。",
   "incorrect": "园区现有约100家会员企业。",
   "note": "数字与中文之间加空格；编号类（如房间号 801 室）不加空格"
  },
  {
   "id": "M3",
   "rule": "数字与单位符号之间不加空格",
   "correct": "会议室面积 240㎡（最大容量 85%）。",
   "incorrect": "会议室面积 240 ㎡（最大容量 85 %）。",
   "note": "px、%、㎡、°等单位符号紧贴数字；复合单位（如 kg/㎡）同样紧贴"
  },
  {
   "id": "M4",
   "rule": "全角与半角标点分场景使用",
   "correct": "欢迎入驻，共享空间；营业时间为 9:00–21:00。",
   "incorrect": "欢迎入驻,共享空间;营业时间为 9：00–21：00。",
   "note": "中文语境用全角标点；代码、英文语境与时间/数字区间用半角"
  },
  {
   "id": "M5",
   "rule": "中西文混排基线对齐",
   "correct": "同一行内西文与中文以基线（baseline）对齐，禁用垂直居中强制对齐。",
   "incorrect": "西文以 visual center 对齐，导致与中文基线错位、字号显得偏大。",
   "note": "Figma 中保持默认 baseline 对齐；行内混排不做单独 vertical-align 调整"
  },
  {
   "id": "M6",
   "rule": "表格与数据列数字使用等宽数字（tabular-nums）",
   "correct": "对账表格：1,280 / 96 / 3,204（等宽数字列对齐）。",
   "incorrect": "对账表格用比例数字，1,280 / 96 / 3,204 上下错位。",
   "note": "JetBrains Mono 自带等宽数字；Inter 需开启 tnum 特性"
  },
  {
   "id": "M7",
   "rule": "省略号与破折号使用中文全角形式",
   "correct": "名额有限，先到先得……详情见入驻指南。",
   "incorrect": "名额有限，先到先得...详情见入驻指南 - 完。",
   "note": "中文语境用 …… 与 ——，不用西文三点省略号与短破折号"
  }
 ],
 "taboos": [
  {
   "id": "T1",
   "name": "拉伸字体",
   "desc": "禁止水平/垂直拉伸或压缩字体（非等比缩放）；需要窄版效果时选用字体的 Condensed 变体或换字体。"
  },
  {
   "id": "T2",
   "name": "中文斜体",
   "desc": "禁止对中文使用斜体（italic/oblique）；强调用字重（Medium/Bold）或颜色替代。"
  },
  {
   "id": "T3",
   "name": "低于最小字号",
   "desc": "界面文字最小 12px（辅助文字级）；任何场景不得出现低于 12px 的正文文字；印刷场景最小 6pt。"
  },
  {
   "id": "T4",
   "name": "大段反白小字",
   "desc": "禁止深色背景上大段反白的小字号正文（≤14px）；反白仅限短标签/数字/按钮文字，且字重不低于 Medium。"
  }
 ],
 "fallbacks": [
  "Windows: Inter, \"Source Han Sans SC\", \"Microsoft YaHei\", \"Segoe UI\", sans-serif",
  "macOS: Inter, \"Source Han Sans SC\", \"PingFang SC\", \"Helvetica Neue\", sans-serif",
  "Mobile (iOS / Android / HarmonyOS): Inter, \"Source Han Sans SC\", \"PingFang SC\", \"MiSans\", \"HarmonyOS Sans SC\", \"Roboto\", sans-serif"
 ]
};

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
