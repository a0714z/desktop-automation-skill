#!/bin/bash

echo "=== Phase 1 功能测试 ==="
echo ""

cd "$(dirname "$0")"

echo "1. 测试点击 (click)..."
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.5, "y_pct": 0.5}'
echo ""

echo "2. 测试点击 + 延迟 (click + delay_ms)..."
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.5, "y_pct": 0.5, "delay_ms": 500}'
echo ""

echo "3. 测试输入文字 (type)..."
python3 scripts/app_controller.py '{"action": "type", "text": "Hello World"}'
echo ""

echo "4. 测试单键 (key - return)..."
python3 scripts/app_controller.py '{"action": "key", "key": "return"}'
echo ""

echo "5. 测试组合键 (key - cmd+c)..."
python3 scripts/app_controller.py '{"action": "key", "key": "c", "modifiers": ["cmd"]}'
echo ""

echo "6. 测试组合键 (key - cmd+shift+4)..."
python3 scripts/app_controller.py '{"action": "key", "key": "4", "modifiers": ["cmd", "shift"]}'
echo ""

echo "7. 测试错误处理 (缺少参数)..."
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.5}'
echo ""

echo "8. 测试错误处理 (无效 action)..."
python3 scripts/app_controller.py '{"action": "invalid"}'
echo ""

echo "=== 测试完成 ==="
