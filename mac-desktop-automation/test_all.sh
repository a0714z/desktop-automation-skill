#!/bin/bash
# test_all.sh - 运行所有测试

cd "$(dirname "$0")"

echo "======================================"
echo "Mac Desktop Automation - 完整测试"
echo "======================================"
echo ""

echo "Phase 1: 基础功能"
echo "-----------------"
bash test_phase1.sh
echo ""

echo "Phase 2: 错误处理与调试"
echo "-----------------------"
bash test_phase2.sh
echo ""

echo "Phase 3: 坐标精度"
echo "-----------------"
bash test_phase3.sh
echo ""

echo "Phase 4: 高级功能"
echo "-----------------"
bash test_phase4.sh
echo ""

echo "======================================"
echo "所有测试完成！"
echo "======================================"
