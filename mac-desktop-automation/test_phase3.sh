#!/bin/bash

echo "=== Phase 3 功能测试 - 坐标精度 ==="
echo ""

cd "$(dirname "$0")"

echo "1. 测试像素坐标 (x_px, y_px)..."
python3 scripts/app_controller.py '{"action": "click", "x_px": 1000, "y_px": 600}'
echo ""

echo "2. 测试像素坐标 + 偏移量..."
python3 scripts/app_controller.py '{"action": "click", "x_px": 1000, "y_px": 600, "offset_x": 50, "offset_y": -30}'
echo ""

echo "3. 测试比例坐标 (x_pct, y_pct)..."
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.5, "y_pct": 0.5}'
echo ""

echo "4. 测试比例坐标 + 偏移量..."
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.5, "y_pct": 0.5, "offset_x": 100, "offset_y": -50}'
echo ""

echo "5. 测试错误处理（缺少坐标）..."
python3 scripts/app_controller.py '{"action": "click", "x_px": 1000}'
echo ""

echo "=== 测试完成 ==="
