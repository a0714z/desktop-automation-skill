#!/usr/bin/env python3
"""
WeChat Core Operations V2 - Fixed Version
Base functions for all WeChat automation tasks.
"""

import subprocess
import os
import glob
from datetime import datetime


def cleanup_screenshots():
    """Remove all old WeChat screenshots."""
    patterns = ["/tmp/wechat*.png", "/tmp/wx_*.png", "/tmp/wx_confirm_*.png", "/tmp/wx_verify_*.png"]
    for pattern in patterns:
        for f in glob.glob(pattern):
            try:
                os.remove(f)
            except:
                pass


def capture_screenshot(prefix="wx"):
    """Capture screenshot with timestamp and random suffix to ensure uniqueness."""
    import random
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    random_suffix = random.randint(1000, 9999)
    filename = f"/tmp/{prefix}_{timestamp}_{random_suffix}.png"
    result = subprocess.run(['screencapture', '-x', filename],
                          capture_output=True, text=True)
    if result.returncode != 0:
        raise Exception(f"Screenshot failed: {result.stderr}")
    return filename


def activate_wechat():
    """Step 1: Activate WeChat application."""
    script = '''
tell application "WeChat"
    activate
end tell
delay 0.5
tell application "System Events"
    tell process "WeChat"
        set frontmost to true
    end tell
end tell
'''
    result = subprocess.run(['osascript', '-e', script], 
                          capture_output=True, text=True)
    if result.returncode != 0:
        raise Exception(f"Failed to activate WeChat: {result.stderr}")
    return True


def get_current_chat_info():
    """
    Get current chat window title to determine position.
    Returns the chat name shown in the header.
    """
    script = '''
tell application "System Events"
    tell process "WeChat"
        try
            set winName to name of window 1
            return winName
        on error
            return "Unknown"
        end try
    end tell
end tell
'''
    result = subprocess.run(['osascript', '-e', script],
                          capture_output=True, text=True)
    return result.stdout.strip()


def navigate_to_chat_by_position(current_pos, target_pos):
    """
    Navigate to target chat using arrow keys based on relative position.
    Uses Home key to ensure consistent starting position.
    
    Args:
        current_pos: Current chat position in list (1-based)
        target_pos: Target chat position in list (1-based)
    """
    script_parts = ['tell application "System Events"',
                   '    tell process "WeChat"',
                   '        set frontmost to true',
                   '        delay 0.3',
                   '        -- Click on sidebar to focus',
                   '        click at {535, 430}',
                   '        delay 0.3',
                   '        -- Press Home key to go to top of list',
                   '        key code 115',
                   '        delay 0.3']
    
    # Navigate to target position (1-based, so subtract 1)
    moves = target_pos - 1
    for _ in range(moves):
        script_parts.append('        key code 125 -- down arrow')
        script_parts.append('        delay 0.15')
    
    script_parts.append('        key code 36 -- return to open')
    script_parts.append('        delay 1.5')
    script_parts.append('    end tell')
    script_parts.append('end tell')
    
    script = '\n'.join(script_parts)
    
    result = subprocess.run(['osascript', '-e', script],
                          capture_output=True, text=True)
    
    if result.returncode != 0:
        raise Exception(f"Navigation failed: {result.stderr}")
    
    return True


def find_and_open_chat(contact_name):
    """
    Step 2: CRITICAL - Find contact and open chat window using search.
    This must be called before any chat operation.
    """
    # Use Command+F to open search, then type contact name
    script = f'''
tell application "System Events"
    tell process "WeChat"
        set frontmost to true
        delay 0.3
        
        -- Use Command+F to open search dialog
        keystroke "f" using command down
        delay 0.5
        
        -- Select all existing text and delete (Command+A then Delete)
        keystroke "a" using command down
        delay 0.2
        key code 51
        delay 0.2
        
        -- Type contact name
        keystroke "{contact_name}"
        delay 0.8
        
        -- Press Enter to select first result
        key code 36
        delay 1
        
        -- Press Escape to close search dialog if still open
        key code 53
        delay 0.3
        
        return "Opened"
    end tell
end tell
'''
    
    result = subprocess.run(['osascript', '-e', script],
                          capture_output=True, text=True)
    
    if result.returncode != 0:
        raise Exception(f"Failed to open chat with {contact_name}: {result.stderr}")
    
    return True


def send_message_to_current_chat(message, input_x=1160, input_y=820):
    """Step 3a: Send message to currently opened chat."""
    # Copy to clipboard
    process = subprocess.Popen(['pbcopy'], stdin=subprocess.PIPE)
    process.communicate(message.encode('utf-8'))
    
    script = f'''
tell application "System Events"
    tell process "WeChat"
        set frontmost to true
        delay 0.3
        click at {{{input_x}, {input_y}}}
        delay 0.3
        -- Clear any existing text first
        keystroke "a" using command down
        delay 0.2
        key code 51
        delay 0.2
        -- Paste message
        keystroke "v" using command down
        delay 0.3
        key code 36
        delay 0.5
    end tell
end tell
'''
    
    result = subprocess.run(['osascript', '-e', script],
                          capture_output=True, text=True)
    
    if result.returncode != 0:
        raise Exception(f"Failed to send message: {result.stderr}")
    
    return True


def get_chat_history_screenshot():
    """Step 3b: Capture current chat window to view messages."""
    return capture_screenshot("wx_chat")


# High-level workflow functions
def open_chat(contact_name):
    """
    Complete Step 1+2: Open specific chat window.
    Returns screenshot path for verification.
    """
    cleanup_screenshots()
    activate_wechat()
    find_and_open_chat(contact_name)
    screenshot = capture_screenshot("wx_opened")
    return screenshot


def send_message(contact_name, message):
    """
    Complete workflow: Open chat + Send message.
    """
    cleanup_screenshots()
    activate_wechat()
    find_and_open_chat(contact_name)
    confirm_shot = capture_screenshot("wx_confirm")
    send_message_to_current_chat(message)
    final_shot = capture_screenshot("wx_sent")
    return {
        "confirm_screenshot": confirm_shot,
        "final_screenshot": final_shot
    }


def view_chat(contact_name):
    """
    Complete workflow: Open chat + Capture to view messages.
    """
    cleanup_screenshots()
    activate_wechat()
    find_and_open_chat(contact_name)
    screenshot = capture_screenshot("wx_view")
    return screenshot


def navigate_chat(current_chat_name, target_chat_name, current_pos, target_pos):
    """
    Navigate from current chat to target chat using position-based navigation.
    
    Args:
        current_chat_name: Name of current chat (for verification)
        target_chat_name: Name of target chat
        current_pos: Current position in list (1-based)
        target_pos: Target position in list (1-based)
    """
    cleanup_screenshots()
    activate_wechat()
    
    # Verify current chat
    actual_chat = get_current_chat_info()
    if current_chat_name not in actual_chat:
        print(f"Warning: Expected '{current_chat_name}' but found '{actual_chat}'")
    
    # Navigate to target
    navigate_to_chat_by_position(current_pos, target_pos)
    
    screenshot = capture_screenshot("wx_navigated")
    return screenshot


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: wechat_core_v2.py <command> [args...]")
        print("Commands:")
        print("  open '联系人名称'     - Open chat window")
        print("  send '联系人' '消息'  - Send message")
        print("  view '联系人名称'     - View chat history")
        print("  nav '当前' '目标' 当前位置 目标位置 - Navigate between chats")
        print("  info                  - Get current chat info")
        sys.exit(1)
    
    command = sys.argv[1]
    
    try:
        if command == "open" and len(sys.argv) > 2:
            shot = open_chat(sys.argv[2])
            print(f"✅ Chat opened: {shot}")
        
        elif command == "send" and len(sys.argv) > 3:
            result = send_message(sys.argv[2], sys.argv[3])
            print(f"✅ Message sent")
            print(f"   Confirm: {result['confirm_screenshot']}")
            print(f"   Final: {result['final_screenshot']}")
        
        elif command == "view" and len(sys.argv) > 2:
            shot = view_chat(sys.argv[2])
            print(f"✅ Chat viewed: {shot}")
        
        elif command == "nav" and len(sys.argv) > 5:
            shot = navigate_chat(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
            print(f"✅ Navigated: {shot}")
        
        elif command == "info":
            info = get_current_chat_info()
            print(f"Current chat: {info}")
        
        else:
            print("Invalid command or missing arguments")
            sys.exit(1)
    
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
