#!/bin/bash

echo "=== Phase 2 功能测试 ==="
echo ""

cd "$(dirname "$0")"

echo "1. 测试验证截图 (verify=true)..."
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.5, "y_pct": 0.5, "verify": true}'
echo ""

echo "2. 测试失败自动截图 (缺少必需参数)..."
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.5}'
echo ""

echo "3. 测试重试机制 (max_retries=2)..."
python3 scripts/app_controller.py '{"action": "invalid", "max_retries": 2, "retry_delay_ms": 500}'
echo ""

echo "4. 测试带延迟+验证的组合..."
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.5, "y_pct": 0.5, "delay_ms": 300, "verify": true}'
echo ""

echo "=== 测试完成 ==="
echo ""
echo "检查 /tmp/hs_verify_*.png 查看自动截图文件"
