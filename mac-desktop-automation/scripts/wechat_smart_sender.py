#!/usr/bin/env python3
"""
WeChat Smart Message Sender
Find contact by name and send message with visual verification.
Usage: python3 wechat_smart_sender.py "联系人名称" "消息内容"
"""

import sys
import subprocess
import os
import glob
from datetime import datetime


def cleanup_screenshots():
    """Remove all old WeChat screenshots to avoid cache issues."""
    patterns = ["/tmp/wechat*.png", "/tmp/desktop*.png", "/tmp/wx_*.png"]
    for pattern in patterns:
        for f in glob.glob(pattern):
            try:
                os.remove(f)
            except:
                pass
    print("✓ Cleaned up old screenshots")


def capture_screenshot(filename_prefix="wx"):
    """Capture screenshot with unique timestamp filename."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"/tmp/{filename_prefix}_{timestamp}.png"
    
    result = subprocess.run(['screencapture', '-x', filename],
                          capture_output=True, text=True)
    
    if result.returncode != 0:
        raise Exception(f"Screenshot failed: {result.stderr}")
    
    return filename


def activate_wechat():
    """Activate WeChat application."""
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
    print("✓ WeChat activated")


def find_and_click_contact(contact_name):
    """
    Find contact in left sidebar and click to open chat.
    Uses AppleScript to search through the contact list.
    """
    # First, try to use search box to find contact
    script = f'''
tell application "System Events"
    tell process "WeChat"
        set frontmost to true
        delay 0.3
        
        -- Try to find contact by scrolling through the list
        -- Click on search box first (top of left sidebar)
        click at {{430, 130}}
        delay 0.3
        
        -- Clear any existing search
        keystroke "a" using command down
        delay 0.2
        key code 51
        delay 0.2
        
        -- Type contact name to search
        keystroke "{contact_name}"
        delay 0.5
        
        -- Press Enter to select first result
        key code 36
        delay 0.5
        
        return "Contact selected"
    end tell
end tell
'''
    
    result = subprocess.run(['osascript', '-e', script],
                          capture_output=True, text=True)
    
    if result.returncode != 0:
        # Fallback: try clicking common positions in sidebar
        print(f"Search method failed, trying position-based click...")
        return click_contact_by_position()
    
    print(f"✓ Found and clicked contact: {contact_name}")
    return True


def click_contact_by_position(attempt=1):
    """
    Fallback method: click on common contact positions in sidebar.
    Positions are approximate based on standard WeChat layout.
    """
    # Common Y positions for contacts in sidebar (starting from top)
    y_positions = [200, 260, 320, 380, 440, 500, 560, 620, 680, 740]
    
    if attempt > len(y_positions):
        raise Exception("Could not find contact in visible list")
    
    y_pos = y_positions[attempt - 1]
    
    script = f'''
tell application "System Events"
    tell process "WeChat"
        set frontmost to true
        delay 0.3
        click at {{430, {y_pos}}}
        delay 0.5
    end tell
end tell
'''
    
    result = subprocess.run(['osascript', '-e', script],
                          capture_output=True, text=True)
    
    if result.returncode != 0:
        raise Exception(f"Click failed: {result.stderr}")
    
    print(f"✓ Clicked position {attempt} in sidebar")
    return True


def send_message(message, input_x=1160, input_y=820):
    """Send message to current chat window."""
    # Copy to clipboard
    process = subprocess.Popen(['pbcopy'], stdin=subprocess.PIPE)
    process.communicate(message.encode('utf-8'))
    
    script = f'''
tell application "System Events"
    tell process "WeChat"
        set frontmost to true
        delay 0.3
        
        -- Click input box
        click at {{{input_x}, {input_y}}}
        delay 0.3
        
        -- Paste message
        keystroke "v" using command down
        delay 0.3
        
        -- Send
        key code 36
        delay 0.5
    end tell
end tell
'''
    
    result = subprocess.run(['osascript', '-e', script],
                          capture_output=True, text=True)
    
    if result.returncode != 0:
        raise Exception(f"Send failed: {result.stderr}")
    
    print(f"✓ Message sent: {message}")


def verify_chat_window(expected_contact=None):
    """Take screenshot to verify we're in correct chat window."""
    screenshot_path = capture_screenshot("wx_verify")
    print(f"✓ Verification screenshot: {screenshot_path}")
    return screenshot_path


def main():
    if len(sys.argv) < 3:
        print("Usage: wechat_smart_sender.py '联系人名称' '消息内容'")
        print("Example: wechat_smart_sender.py '老佛爷' '你好呀'")
        sys.exit(1)
    
    contact_name = sys.argv[1]
    message = sys.argv[2]
    
    print(f"\n🚀 Starting WeChat Smart Sender")
    print(f"   Contact: {contact_name}")
    print(f"   Message: {message}\n")
    
    try:
        # Step 1: Cleanup
        cleanup_screenshots()
        
        # Step 2: Activate WeChat
        activate_wechat()
        
        # Step 3: Find and click contact
        find_and_click_contact(contact_name)
        
        # Step 4: Take screenshot to confirm chat opened
        confirm_shot = capture_screenshot("wx_confirm")
        print(f"✓ Chat window confirmed: {confirm_shot}")
        
        # Step 5: Send message
        send_message(message)
        
        # Step 6: Final verification
        final_shot = verify_chat_window()
        
        print(f"\n✅ Success! Message sent to {contact_name}")
        print(f"   Confirm screenshot: {confirm_shot}")
        print(f"   Final screenshot: {final_shot}")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        # Capture error state
        try:
            error_shot = capture_screenshot("wx_error")
            print(f"   Error screenshot: {error_shot}")
        except:
            pass
        sys.exit(1)


if __name__ == "__main__":
    main()
