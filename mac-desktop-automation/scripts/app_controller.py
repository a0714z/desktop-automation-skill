import sys
import json
import os
import time
import subprocess
from datetime import datetime

def capture_screen():
    """捕获屏幕截图，返回文件路径"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"/tmp/hs_verify_{timestamp}.png"
    
    # 使用 screencapture 命令截图
    result = subprocess.run(
        ["screencapture", "-x", filename],
        capture_output=True
    )
    
    if result.returncode == 0:
        return filename
    return None

def get_screen_resolution():
    """获取主屏幕分辨率"""
    result = subprocess.run(
        ["/usr/local/bin/hs", "-c", "local f=hs.screen.primaryScreen():fullFrame(); return f.w, f.h"],
        capture_output=True, text=True
    )
    if result.returncode == 0:
        try:
            # 解析输出
            output = result.stdout.strip()
            # 处理可能的多个返回值
            parts = output.replace('return', '').strip().split()
            if len(parts) >= 2:
                return int(float(parts[0])), int(float(parts[1]))
        except:
            pass
    # 默认分辨率
    return 1920, 1080

def get_pixel_coord(x_pct, y_pct, x_px, y_px, offset_x, offset_y):
    """将各种坐标格式转换为像素坐标"""
    has_pct = x_pct is not None and y_pct is not None
    has_px = x_px is not None and y_px is not None
    
    if not has_pct and not has_px:
        return None, None, None
    
    if has_px:
        # 使用像素坐标 + 偏移量
        final_x = x_px + offset_x
        final_y = y_px + offset_y
        coord_type = "pixel"
    else:
        # 使用比例坐标转换为像素
        screen_w, screen_h = get_screen_resolution()
        final_x = int(screen_w * x_pct) + offset_x
        final_y = int(screen_h * y_pct) + offset_y
        coord_type = "ratio"
    
    return final_x, final_y, coord_type

def execute_action(action_data, attempt=1):
    action = action_data.get("action")
    delay_ms = action_data.get("delay_ms", 0)
    verify = action_data.get("verify", False)
    max_retries = action_data.get("max_retries", 1)
    retry_delay_ms = action_data.get("retry_delay_ms", 500)
    
    # 坐标参数
    x_pct = action_data.get("x_pct")
    y_pct = action_data.get("y_pct")
    x_px = action_data.get("x_px")
    y_px = action_data.get("y_px")
    offset_x = action_data.get("offset_x", 0)
    offset_y = action_data.get("offset_y", 0)
    
    result = {
        "success": False,
        "action": action,
        "message": "",
        "attempt": attempt
    }

    if action == "click":
        # 获取像素坐标
        final_x, final_y, coord_type = get_pixel_coord(x_pct, y_pct, x_px, y_px, offset_x, offset_y)
        
        if final_x is None:
            result["message"] = "Error: Must provide either (x_pct, y_pct) or (x_px, y_px) for click action"
            return result
        
        # 构建 Hammerspoon 命令
        hs_command = f'hs.eventtap.leftClick({{x={final_x}, y={final_y}}})'
        exit_code = os.system(f'/usr/local/bin/hs -c "{hs_command}"')
        
        if exit_code == 0:
            result["success"] = True
            result["message"] = f"Successfully clicked at X: {final_x}, Y: {final_y}"
            result["coord_type"] = coord_type
            result["final_x"] = final_x
            result["final_y"] = final_y
        else:
            result["message"] = f"Failed to execute click command (exit code: {exit_code})"

    elif action == "drag":
        # 拖拽操作
        start_x_pct = action_data.get("start_x_pct")
        start_y_pct = action_data.get("start_y_pct")
        start_x_px = action_data.get("start_x_px")
        start_y_px = action_data.get("start_y_px")
        end_x_pct = action_data.get("end_x_pct")
        end_y_pct = action_data.get("end_y_pct")
        end_x_px = action_data.get("end_x_px")
        end_y_px = action_data.get("end_y_px")
        duration = action_data.get("duration", 0.5)  # 拖拽持续时间（秒）
        
        # 获取起始和结束坐标
        start_x, start_y, start_type = get_pixel_coord(start_x_pct, start_y_pct, start_x_px, start_y_px, 0, 0)
        end_x, end_y, end_type = get_pixel_coord(end_x_pct, end_y_pct, end_x_px, end_y_px, 0, 0)
        
        if start_x is None or end_x is None:
            result["message"] = "Error: Must provide start and end coordinates for drag action"
            return result
        
        # 构建 Hammerspoon 拖拽命令
        hs_command = (
            f'local start={{x={start_x}, y={start_y}}}; '
            f'local finish={{x={end_x}, y={end_y}}}; '
            f'hs.eventtap.event.newMouseEvent(hs.eventtap.event.types.leftMouseDown, start):post(); '
            f'hs.timer.usleep(100000); '
            f'hs.mouse.absolutePosition(finish); '
            f'hs.timer.usleep(100000); '
            f'hs.eventtap.event.newMouseEvent(hs.eventtap.event.types.leftMouseUp, finish):post()'
        )
        exit_code = os.system(f'/usr/local/bin/hs -c "{hs_command}"')
        
        if exit_code == 0:
            result["success"] = True
            result["message"] = f"Successfully dragged from ({start_x}, {start_y}) to ({end_x}, {end_y})"
            result["start_x"] = start_x
            result["start_y"] = start_y
            result["end_x"] = end_x
            result["end_y"] = end_y
            result["duration"] = duration
        else:
            result["message"] = f"Failed to execute drag command (exit code: {exit_code})"

    elif action == "scroll":
        # 滚动操作
        direction = action_data.get("direction", "down")
        amount = action_data.get("amount", 3)
        
        # 获取当前鼠标位置
        result_mouse = subprocess.run(
            ["/usr/local/bin/hs", "-c", "local p=hs.mouse.getAbsolutePosition(); return p.x, p.y"],
            capture_output=True, text=True
        )
        
        # 计算滚动量
        if direction in ["up", "down"]:
            scroll_x = 0
            scroll_y = amount if direction == "down" else -amount
        else:  # left, right
            scroll_x = amount if direction == "right" else -amount
            scroll_y = 0
        
        # 构建 Hammerspoon 滚动命令（需要三个参数：偏移量、修饰键、单位类型）
        hs_command = f'hs.eventtap.scrollWheel({{{scroll_y}, {scroll_x}}}, {{}}, "line")'
        exit_code = os.system(f'/usr/local/bin/hs -c "{hs_command}"')
        
        if exit_code == 0:
            result["success"] = True
            result["message"] = f"Successfully scrolled {direction} by {amount} units"
            result["direction"] = direction
            result["amount"] = amount
        else:
            result["message"] = f"Failed to execute scroll command (exit code: {exit_code})"

    elif action == "wait":
        # 等待操作（纯延迟）
        wait_ms = action_data.get("wait_ms", 1000)
        time.sleep(wait_ms / 1000.0)
        result["success"] = True
        result["message"] = f"Waited for {wait_ms}ms"
        result["wait_ms"] = wait_ms

    elif action == "type":
        text = action_data.get("text")
        
        if text is None:
            result["message"] = "Error: text is required for type action"
            return result
            
        # 转义特殊字符，避免破坏 Lua 字符串
        escaped_text = text.replace('"', '\\"').replace("'", "\\'")
        hs_command = f'hs.eventtap.keyStrokes("{escaped_text}")'
        exit_code = os.system(f'/usr/local/bin/hs -c \'{hs_command}\'')
        
        if exit_code == 0:
            result["success"] = True
            result["message"] = f"Successfully typed text"
        else:
            result["message"] = f"Failed to execute type command (exit code: {exit_code})"

    elif action == "key":
        key = action_data.get("key")
        modifiers = action_data.get("modifiers", [])
        
        if key is None:
            result["message"] = "Error: key is required for key action"
            return result
        
        # 处理 Hammerspoon 特殊按键名
        key_mapping = {
            "return": "return",
            "enter": "return",
            "esc": "escape",
            "escape": "escape",
            "space": "space",
            "tab": "tab",
            "delete": "delete",
            "backspace": "delete",
            "left": "left",
            "right": "right",
            "up": "up",
            "down": "down",
            "home": "home",
            "end": "end",
            "pageup": "pageup",
            "pagedown": "pagedown"
        }
        
        # 转换按键名
        hs_key = key_mapping.get(key.lower(), key)
        
        # 构建 modifier 字符串
        if modifiers:
            mod_list = [f'"{m}"' for m in modifiers]
            mod_str = f'{{"{",".join(mod_list)}"}}'
        else:
            mod_str = '{}'
        
        # Lua 关键字需要用方括号语法
        if hs_key in ['return', 'end']:
            hs_command = f'hs.eventtap.keyStroke({mod_str}, [[{hs_key}]])'
        else:
            hs_command = f"hs.eventtap.keyStroke({mod_str}, '{hs_key}')"
        exit_code = os.system(f'/usr/local/bin/hs -c "{hs_command}"')
        
        if exit_code == 0:
            result["success"] = True
            mod_desc = "+".join(modifiers) + "+" if modifiers else ""
            result["message"] = f"Successfully pressed {mod_desc}{key}"
        else:
            result["message"] = f"Failed to execute key command (exit code: {exit_code})"

    else:
        result["message"] = f"Error: Unknown action '{action}'. Supported: click, drag, scroll, wait, type, key"

    # 执行延迟（如果有）
    if delay_ms > 0 and action != "wait":
        time.sleep(delay_ms / 1000.0)
        result["delay_ms"] = delay_ms

    # 验证截图（如果请求）
    if verify:
        screenshot_path = capture_screen()
        if screenshot_path:
            result["verify_screenshot"] = screenshot_path

    # 失败处理：截图 + 重试
    if not result["success"]:
        # 失败时自动截图
        error_screenshot = capture_screen()
        if error_screenshot:
            result["error_screenshot"] = error_screenshot
        
        # 重试机制
        if attempt < max_retries:
            result["will_retry"] = True
            result["retry_delay_ms"] = retry_delay_ms
            
            # 等待后重试
            time.sleep(retry_delay_ms / 1000.0)
            
            # 递归重试
            retry_result = execute_action(action_data, attempt + 1)
            
            # 合并结果
            retry_result["previous_attempts"] = result
            return retry_result
        else:
            result["will_retry"] = False
            result["max_retries_reached"] = True

    return result

if __name__ == "__main__":
    try:
        input_data = json.loads(sys.argv[1])
        result = execute_action(input_data)
        print(json.dumps(result, ensure_ascii=False))
    except json.JSONDecodeError as e:
        print(json.dumps({"success": False, "message": f"Invalid JSON input: {str(e)}"}, ensure_ascii=False))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({"success": False, "message": f"Error: {str(e)}"}, ensure_ascii=False))
        sys.exit(1)
