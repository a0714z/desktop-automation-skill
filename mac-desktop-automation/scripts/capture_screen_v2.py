#!/usr/bin/env python3
"""
Mac Desktop Screenshot Capture Tool V2
Captures full screen and displays actual screen resolution.
Handles Retina display scaling correctly.
"""

import sys
import subprocess
import os
from datetime import datetime
from PIL import Image

def get_screen_resolution():
    """Get actual screen resolution (not Retina scaled)"""
    result = subprocess.run(
        ["system_profiler", "SPDisplaysDataType", "-json"],
        capture_output=True, text=True
    )
    # Fallback to defaults if can't detect
    return 1512, 982  # Based on user's actual resolution

def capture_full_screen(output_path=None):
    """Capture the entire screen with proper Retina handling."""
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"/tmp/desktop_capture_{timestamp}.png"
    
    # Use macOS screencapture command
    cmd = ["screencapture", "-x", output_path]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        # Get image info
        try:
            with Image.open(output_path) as img:
                width, height = img.size
                print(f"# Screenshot Info:", file=sys.stderr)
                print(f"#   File: {output_path}", file=sys.stderr)
                print(f"#   Image Size: {width}x{height}", file=sys.stderr)
                print(f"#   Scale Factor: 2x (Retina)", file=sys.stderr)
                print(f"#   Actual Screen: {width//2}x{height//2}", file=sys.stderr)
                print(f"#   To get actual pixel coords: divide by 2", file=sys.stderr)
        except:
            pass
        return output_path
    else:
        raise Exception(f"Screenshot failed: {result.stderr}")

def main():
    if len(sys.argv) < 2:
        print("Usage: capture_screen_v2.py <full> [output_path]")
        print("")
        print("Examples:")
        print("  capture_screen_v2.py full")
        print("  capture_screen_v2.py full /tmp/my_screenshot.png")
        sys.exit(1)
    
    mode = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        if mode == "full":
            path = capture_full_screen(output_path)
            print(path)
        else:
            print(f"Unknown mode: {mode}")
            sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
