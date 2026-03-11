#!/usr/bin/env python3
"""
WeChat Core Operations
Base functions for all WeChat automation tasks.
All operations start with: 1) Activate WeChat -> 2) Find/Click Contact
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


def find_and_open_chat(contact_name):
    """
    Step 2: CRITICAL - Find contact and open chat window.
    This must be called before any chat operation.
    """
    # Method 1: Use search box
    script = f'''
tell application "System Events"
    tell process "WeChat"
        set frontmost to true
        delay 0.3
        
        -- Click search box (top of left sidebar)
        click at {{430, 130}}
        delay 0.3
        
        -- Clear existing search (Cmd+A then Delete)
        key code 0 using command down
        delay 0.2
        key code 51
        delay 0.2
        
        -- Type contact name
        keystroke "{contact_name}"
        delay 0.5
        
        -- Press Enter to select
        key code 36
        delay 0.5
        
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


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: wechat_core.py <command> [args...]")
        print("Commands:")
        print("  open '联系人名称'     - Open chat window")
        print("  send '联系人' '消息'  - Send message")
        print("  view '联系人名称'     - View chat history")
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
        
        else:
            print("Invalid command or missing arguments")
            sys.exit(1)
    
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
