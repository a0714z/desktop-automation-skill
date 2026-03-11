#!/usr/bin/env python3
"""
Get Cursor Position Tool V2
显示当前鼠标位置的比例坐标（0.000-1.000），并根据实际分辨率计算像素坐标。
Usage: python3 get_cursor_pos.py [--continuous]
"""

import sys
import subprocess
import time

def get_screen_resolution():
    """获取实际屏幕分辨率（非Retina缩放）"""
    result = subprocess.run(
        ["/usr/local/bin/hs", "-c", "local f=hs.screen.primaryScreen():fullFrame(); return f.w, f.h"],
        capture_output=True, text=True
    )
    if result.returncode == 0:
        try:
            output = result.stdout.strip()
            parts = output.replace('return', '').strip().split()
            if len(parts) >= 2:
                return int(float(parts[0])), int(float(parts[1]))
        except:
            pass
    # 默认分辨率
    return 1512, 982

def get_mouse_position():
    """获取当前鼠标位置（像素坐标）"""
    result = subprocess.run(
        ["/usr/local/bin/hs", "-c", "local p=hs.mouse.absolutePosition(); return p.x, p.y"],
        capture_output=True, text=True
    )
    if result.returncode == 0:
        try:
            output = result.stdout.strip()
            parts = output.replace('return', '').strip().split()
            if len(parts) >= 2:
                return int(float(parts[0])), int(float(parts[1]))
        except:
            pass
    return None, None

def main():
    continuous = "--continuous" in sys.argv or "-c" in sys.argv
    
    screen_w, screen_h = get_screen_resolution()
    print(f"实际屏幕分辨率: {screen_w} x {screen_h}")
    print(f"比例坐标范围: 0.000 - 1.000")
    print("=" * 60)
    
    if continuous:
        print("连续模式 - 按 Ctrl+C 退出")
        print("-" * 60)
        try:
            while True:
                x, y = get_mouse_position()
                if x is not None:
                    x_pct = x / screen_w
                    y_pct = y / screen_h
                    # 限制在 0.000-1.000 范围内
                    x_pct = max(0.0, min(1.0, x_pct))
                    y_pct = max(0.0, min(1.0, y_pct))
                    print(f"\r比例: ({x_pct:.3f}, {y_pct:.3f}) | 像素: ({x:4d}, {y:4d})", end="", flush=True)
                time.sleep(0.1)
        except KeyboardInterrupt:
            print("\n\n已退出")
    else:
        x, y = get_mouse_position()
        if x is not None:
            x_pct = x / screen_w
            y_pct = y / screen_h
            # 限制在 0.000-1.000 范围内
            x_pct = max(0.0, min(1.0, x_pct))
            y_pct = max(0.0, min(1.0, y_pct))
            
            print(f"比例坐标: X={x_pct:.3f}, Y={y_pct:.3f}")
            print(f"像素坐标: X={x}, Y={y}")
            print("-" * 60)
            print(f"JSON 格式:")
            print(f'  比例: {{"x_pct": {x_pct:.3f}, "y_pct": {y_pct:.3f}}}')
            print(f'  像素: {{"x_px": {x}, "y_px": {y}}}')
            print(f"\n验证计算:")
            print(f"  {x_pct:.3f} x {screen_w} = {int(x_pct * screen_w)} (实际: {x})")
            print(f"  {y_pct:.3f} x {screen_h} = {int(y_pct * screen_h)} (实际: {y})")
        else:
            print("无法获取鼠标位置")
            sys.exit(1)

if __name__ == "__main__":
    main()
