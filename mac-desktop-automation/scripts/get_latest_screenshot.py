#!/usr/bin/env python3
"""
Get Latest Screenshot Path
Returns the absolute path of the most recent screenshot.
Usage: python3 get_latest_screenshot.py [prefix]
"""

import sys
import glob
import os


def get_latest(prefix="wx"):
    """Get the most recent screenshot file matching prefix."""
    pattern = f"/tmp/{prefix}_*.png"
    files = glob.glob(pattern)
    
    if not files:
        print("ERROR: No screenshots found", file=sys.stderr)
        sys.exit(1)
    
    # Sort by modification time (newest first)
    latest = max(files, key=os.path.getmtime)
    print(latest)
    return latest


if __name__ == "__main__":
    prefix = sys.argv[1] if len(sys.argv) > 1 else "wx"
    get_latest(prefix)
