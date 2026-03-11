#!/bin/bash

echo "=== Phase 5 功能测试 - 工具与示例 ==="
echo ""

cd "$(dirname "$0")"

echo "1. 测试坐标获取工具..."
python3 scripts/get_cursor_pos.py
echo ""

echo "2. 检查示例文件..."
ls -la examples/
echo ""

echo "3. 测试示例脚本语法..."
bash -n examples/send_message.sh && echo "✓ send_message.sh 语法正确"
bash -n examples/copy_paste.sh && echo "✓ copy_paste.sh 语法正确"
bash -n examples/scroll_page.sh && echo "✓ scroll_page.sh 语法正确"
bash -n examples/drag_sort.sh && echo "✓ drag_sort.sh 语法正确"
echo ""

echo "=== 测试完成 ==="
echo ""
echo "可用工具:"
echo "  - python3 scripts/get_cursor_pos.py       # 获取鼠标坐标"
echo "  - python3 scripts/get_cursor_pos.py -c    # 连续获取坐标"
echo ""
echo "可用示例:"
echo "  - examples/send_message.sh '消息内容'      # 发送消息"
echo "  - examples/copy_paste.sh                  # 复制粘贴"
echo "  - examples/scroll_page.sh                 # 滚动页面"
echo "  - examples/drag_sort.sh                   # 拖拽排序"
