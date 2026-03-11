#!/bin/bash

echo "=== Phase 4 功能测试 - 高级功能 ==="
echo ""

cd "$(dirname "$0")"

echo "1. 测试拖拽 (drag)..."
python3 scripts/app_controller.py '{
  "action": "drag",
  "start_x_px": 500,
  "start_y_px": 500,
  "end_x_px": 700,
  "end_y_px": 500
}'
echo ""

echo "2. 测试滚动 - 向下 (scroll down)..."
python3 scripts/app_controller.py '{"action": "scroll", "direction": "down", "amount": 3}'
echo ""

echo "3. 测试滚动 - 向上 (scroll up)..."
python3 scripts/app_controller.py '{"action": "scroll", "direction": "up", "amount": 3}'
echo ""

echo "4. 测试等待 (wait)..."
python3 scripts/app_controller.py '{"action": "wait", "wait_ms": 1000}'
echo ""

echo "5. 测试组合：拖拽 + 等待 + 滚动..."
python3 scripts/app_controller.py '{
  "action": "drag",
  "start_x_px": 600,
  "start_y_px": 600,
  "end_x_px": 800,
  "end_y_px": 600
}'
python3 scripts/app_controller.py '{"action": "wait", "wait_ms": 500}'
python3 scripts/app_controller.py '{"action": "scroll", "direction": "down", "amount": 2}'
echo ""

echo "=== 测试完成 ==="
