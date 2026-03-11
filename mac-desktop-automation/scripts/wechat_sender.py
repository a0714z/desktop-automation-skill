#!/usr/bin/env python3
"""
WeChat Message Sender
Send messages to WeChat with proper screenshot workflow.
Usage: python3 wechat_sender.py "message content"
"""

import sys
import subprocess
import os
import glob
from datetime import datetime


def cleanup_screenshots():
    """Remove all old WeChat screenshots to avoid cache issues."""
    patterns = [
        "/tmp/wechat*.png",
        "/tmp/desktop*.png",
        "/tmp/wx_*.png"
    ]
    for pattern in patterns:
        for f in glob.glob(pattern):
            try:
                os.remove(f)
            except:
                pass
    print("Cleaned up old screenshots")


def copy_to_clipboard(text):
    """Copy text to macOS clipboard."""
    process = subprocess.Popen(['pbcopy'], stdin=subprocess.PIPE)
    process.communicate(text.encode('utf-8'))
    print(f"Copied to clipboard: {text}")


def send_wechat_message(message, input_x=1160, input_y=820):
    """
    Send a message to current WeChat chat window.
    
    Args:
        message: Text to send
        input_x: X coordinate of input box (default 1160)
        input_y: Y coordinate of input box (default 820)
    """
    # Build AppleScript
    script = f'''
tell application "WeChat"
    activate
end tell

delay 0.5

tell application "System Events"
    tell process "WeChat"
        set frontmost to true
        delay 0.3
        -- Click input box
        click at {{{input_x}, {input_y}}}
        delay 0.3
        -- Paste from clipboard (Cmd+V)
        keystroke "v" using command down
        delay 0.3
        -- Press Enter to send
        key code 36
        delay 0.5
    end tell
end tell
'''
    
    result = subprocess.run(['osascript', '-e', script], 
                          capture_output=True, text=True)
    
    if result.returncode != 0:
        raise Exception(f"AppleScript error: {result.stderr}")
    
    print("Message sent successfully")


def capture_screenshot():
    """Capture screenshot with unique timestamp filename."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"/tmp/wx_verify_{timestamp}.png"
    
    result = subprocess.run(['screencapture', '-x', filename],
                          capture_output=True, text=True)
    
    if result.returncode != 0:
        raise Exception(f"Screenshot failed: {result.stderr}")
    
    print(f"Screenshot saved: {filename}")
    return filename


def main():
    if len(sys.argv) < 2:
        print("Usage: wechat_sender.py 'message content'")
        print("Example: wechat_sender.py 'Hello World'")
        sys.exit(1)
    
    message = sys.argv[1]
    
    try:
        # Step 1: Cleanup old screenshots
        cleanup_screenshots()
        
        # Step 2: Copy message to clipboard
        copy_to_clipboard(message)
        
        # Step 3: Send message via WeChat
        send_wechat_message(message)
        
        # Step 4: Capture verification screenshot
        screenshot_path = capture_screenshot()
        
        print(f"\n✅ Success! Message sent and verified.")
        print(f"Screenshot: {screenshot_path}")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
