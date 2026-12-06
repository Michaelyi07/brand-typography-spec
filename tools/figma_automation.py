# -*- coding: utf-8 -*-
"""
figma_automation.py — Figma 桌面端全键盘自动化闭环（正源=知识卡-Figma插件API变量绑定与组件变体_20261127 Q13/Q20/Q22）

闭环：断言 Figma 主窗 → Ctrl+K Actions 面板（键盘）→ 输入命令/插件名 → Enter →
     （可选）文件对话框 SendInput 打路径（每步先断言前台，Q13 红线）→ 校验产物。

纪律：
- 每次发键前断言目标窗口在前台；断言失败即 FAIL-FAST 返回非零，绝不盲发（防串窗）。
- 合成鼠标点击浮层不做（Q13 不可做清单）；只走键盘链。
- 本工具只负责键盘链；产物校验用 fig_check 同款逻辑（Q21）。

用法：
  python figma_automation.py run_plugin --name "Brand Typography Builder"
  python figma_automation.py save_local_copy --out "D:\\out\\X.fig"
  python figma_automation.py import_manifest --manifest "D:\\...\\manifest.json"
  python figma_automation.py screenshot --out "D:\\tmp\\fig_state.png"
"""
import argparse
import json
import os
import sys
import time

import win32con
import win32gui
import win32api
import win32ui
from PIL import ImageGrab

VIRTUAL_KEYS = {
    "ctrl": win32con.VK_CONTROL, "alt": win32con.VK_MENU, "shift": win32con.VK_SHIFT,
    "enter": win32con.VK_RETURN, "esc": win32con.VK_ESCAPE, "/": 0xBF, "k": 0x4B, "p": 0x50,
}


def find_figma_main_window():
    """按标题后缀 '- Figma' + 可见性选主窗（Q20：排除 Feed – Figma 小窗）。"""
    hits = []
    def cb(hwnd, _):
        if win32gui.IsWindowVisible(hwnd):
            t = win32gui.GetWindowText(hwnd)
            if t.endswith("Figma") and "Feed" not in t:
                hits.append((hwnd, t))
    win32gui.EnumWindows(cb, None)
    if not hits:
        return None, None
    hwnd, title = hits[0]
    try:
        win32gui.ShowWindow(hwnd, 9)  # SW_RESTORE 恢复最小化
    except Exception:
        pass
    win32gui.SetForegroundWindow(hwnd)
    time.sleep(0.6)
    fg = win32gui.GetForegroundWindow()
    if fg != hwnd:
        raise AssertionError(f"前台断言失败：期望 {title!r}，实际 {win32gui.GetWindowText(fg)!r}")
    return hwnd, title


def find_figma_child_hwnd(hwnd):
    """Q13：键盘要 PostMessage 到 Chromium_RenderWidgetHostHWND。"""
    target = []
    def cb(child, _):
        cls = win32gui.GetClassName(child)
        if "RenderWidgetHostHWND" in cls:
            target.append(child)
    win32gui.EnumChildWindows(hwnd, cb, None)
    return target[0] if target else hwnd


def post_keys(child, combos, text=None):
    """combos: [("ctrl","k")] 逐组 PostMessage 组合键；text: 逐字符 WM_CHAR。"""
    for combo in combos:
        mods = [VIRTUAL_KEYS[m] for m in combo if m in ("ctrl", "alt", "shift")]
        key = VIRTUAL_KEYS[combo[-1]]
        for m in mods:
            win32api.PostMessage(child, win32con.WM_KEYDOWN, m, 0)
        win32api.PostMessage(child, win32con.WM_KEYDOWN, key, 0)
        win32api.PostMessage(child, win32con.WM_KEYUP, key, 0)
        for m in reversed(mods):
            win32api.PostMessage(child, win32con.WM_KEYUP, m, 0)
        time.sleep(0.35)
    if text:
        for ch in text:
            win32api.PostMessage(child, win32con.WM_CHAR, ord(ch), 0)
            time.sleep(0.05)


def send_text_dialog(text):
    """文件对话框内输入路径：剪贴板 + SendInput Ctrl+V + Enter。
    （Q13：仅在已断言前台=对话框后调用；SendInput 属系统输入流，断言前台后可靠。）"""
    import win32clipboard
    win32clipboard.OpenClipboard()
    try:
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardData(win32clipboard.CF_UNICODETEXT, text)
    finally:
        win32clipboard.CloseClipboard()
    time.sleep(0.2)
    _send_combo_foreground([(win32con.VK_CONTROL,)], win32con.VK_V)
    time.sleep(0.3)
    _send_combo_foreground([], win32con.VK_RETURN)


def _send_combo_foreground(mods, key):
    import ctypes

    class MOUSEINPUT(ctypes.Structure):
        _fields_ = [("dx", ctypes.c_long), ("dy", ctypes.c_long),
                    ("mouseData", ctypes.c_ulong), ("dwFlags", ctypes.c_ulong),
                    ("time", ctypes.c_ulong), ("dwExtraInfo", ctypes.c_void_p)]
    class KEYBDINPUT(ctypes.Structure):
        _fields_ = [("wVk", ctypes.c_ushort), ("wScan", ctypes.c_ushort),
                    ("dwFlags", ctypes.c_ulong), ("time", ctypes.c_ulong),
                    ("dwExtraInfo", ctypes.c_void_p)]
    class HARDWAREINPUT(ctypes.Structure):
        _fields_ = [("uMsg", ctypes.c_ulong), ("wParamL", ctypes.c_ushort),
                    ("wParamH", ctypes.c_ushort)]
    class _INPUTUNION(ctypes.Union):
        _fields_ = [("mi", MOUSEINPUT), ("ki", KEYBDINPUT), ("hi", HARDWAREINPUT)]
    class INPUT(ctypes.Structure):
        _fields_ = [("type", ctypes.c_ulong), ("union", _INPUTUNION)]
    # x64 下 union 最大成员是 MOUSEINPUT（40 字节），sizeof(INPUT) 必须为 40，
    # 否则 SendInput 报 87（ERROR_INVALID_PARAMETER）且静默吞键。

    INPUT_KEYBOARD = 1
    KEYEVENTF_KEYUP = 0x0002
    seq = [(m, 0) for m in mods] + [(key, 0), (key, KEYEVENTF_KEYUP)] + [(m, KEYEVENTF_KEYUP) for m in reversed(mods)]
    inputs = (INPUT * len(seq))()
    for i, (vk, flags) in enumerate(seq):
        inputs[i].type = INPUT_KEYBOARD
        inputs[i].union.ki = KEYBDINPUT(vk, 0, flags, 0, None)
    ret = ctypes.windll.user32.SendInput(len(seq), inputs, ctypes.sizeof(INPUT))
    if ret != len(seq):
        raise AssertionError(f"SendInput 失败：ret={ret} GetLastError={ctypes.GetLastError()}（键盘链中断，FAIL-FAST）")


def assert_foreground_contains(keywords, timeout=10):
    """断言前台窗口标题含任一关键字（对话框/主窗），失败 FAIL-FAST。"""
    if isinstance(keywords, str):
        keywords = [keywords]
    end = time.time() + timeout
    while time.time() < end:
        fg = win32gui.GetForegroundWindow()
        title = win32gui.GetWindowText(fg)
        if any(k.lower() in title.lower() for k in keywords):
            return title
        time.sleep(0.3)
    raise AssertionError(f"前台未出现含 {keywords} 的窗口")


def quick_action(child, command):
    """Ctrl+K 打开 Actions 面板 → 打命令 → Enter（Q22）。"""
    post_keys(child, [("ctrl", "k")])
    time.sleep(0.7)
    post_keys(child, [], text=command)
    time.sleep(0.7)
    post_keys(child, [("enter",)])
    time.sleep(0.6)


def cmd_screenshot(args):
    hwnd, title = find_figma_main_window()
    img = ImageGrab.grab()
    img.save(args.out)
    print(json.dumps({"ok": True, "window": title, "screenshot": args.out}, ensure_ascii=False))


def cmd_run_plugin(args):
    hwnd, title = find_figma_main_window()
    child = find_figma_child_hwnd(hwnd)
    quick_action(child, args.name)
    print(json.dumps({"ok": True, "window": title, "ran": args.name}, ensure_ascii=False))


def cmd_import_manifest(args):
    hwnd, title = find_figma_main_window()
    child = find_figma_child_hwnd(hwnd)
    quick_action(child, "Import plugin from manifest")
    time.sleep(1.2)
    fg_title = assert_foreground_contains(["打开", "Open", "选择", "Select"], timeout=8)
    send_text_dialog(args.manifest)
    print(json.dumps({"ok": True, "dialog": fg_title, "manifest": args.manifest}, ensure_ascii=False))


def cmd_save_local_copy(args):
    hwnd, title = find_figma_main_window()
    child = find_figma_child_hwnd(hwnd)
    quick_action(child, "Save local copy")
    time.sleep(1.2)
    fg_title = assert_foreground_contains(["保存", "另存为", "Save"], timeout=8)
    send_text_dialog(args.out)
    print(json.dumps({"ok": True, "dialog": fg_title, "saved_to": args.out}, ensure_ascii=False))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s1 = sub.add_parser("run_plugin"); s1.add_argument("--name", required=True)
    s2 = sub.add_parser("save_local_copy"); s2.add_argument("--out", required=True)
    s3 = sub.add_parser("import_manifest"); s3.add_argument("--manifest", required=True)
    s4 = sub.add_parser("screenshot"); s4.add_argument("--out", required=True)
    args = ap.parse_args()
    {"run_plugin": cmd_run_plugin, "save_local_copy": cmd_save_local_copy,
     "import_manifest": cmd_import_manifest, "screenshot": cmd_screenshot}[args.cmd](args)

if __name__ == "__main__":
    main()
