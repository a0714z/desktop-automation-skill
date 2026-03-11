#!/usr/bin/env python3
"""
Mac Desktop Screenshot Capture Tool
Captures full screen or specific regions using macOS built-in tools.
"""

import sys
import subprocess
import os
from datetime import datetime
from pathlib import Path


def capture_full_screen(output_path=None):
    """Capture the entire screen."""
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"/tmp/desktop_capture_{timestamp}.png"
    
    # Use macOS screencapture command
    cmd = ["screencapture", "-x", output_path]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        return output_path
    else:
        raise Exception(f"Screenshot failed: {result.stderr}")


def capture_window(window_name=None):
    """Capture a specific window by name."""
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"/tmp/window_capture_{timestamp}.png"
    
    # Use macOS screencapture with window option
    cmd = ["screencapture", "-xw", output_path]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        return output_path
    else:
        raise Exception(f"Window capture failed: {result.stderr}")


def main():
    if len(sys.argv) < 2:
        print("Usage: capture_screen.py <full|window> [output_path]")
        sys.exit(1)
    
    mode = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        if mode == "full":
            path = capture_full_screen(output_path)
        elif mode == "window":
            path = capture_window(output_path)
        else:
            print(f"Unknown mode: {mode}")
            sys.exit(1)
        
        print(path)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
