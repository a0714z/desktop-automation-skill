#!/bin/bash
# send_message.sh - 发送消息到当前聊天窗口
# 用法: ./send_message.sh "要发送的消息"

cd "$(dirname "$0")/.."

if [ $# -lt 1 ]; then
    echo "用法: $0 \"要发送的消息\""
    echo "示例: $0 \"你好，这是自动发送的消息\""
    exit 1
fi

MESSAGE="$1"

# 配置：根据实际情况修改这些坐标
INPUT_BOX_X=1200
INPUT_BOX_Y=900

echo "准备发送消息: $MESSAGE"
echo ""

# 1. 点击输入框
echo "1. 点击输入框..."
python3 scripts/app_controller.py "{\"action\": \"click\", \"x_px\": $INPUT_BOX_X, \"y_px\": $INPUT_BOX_Y, \"delay_ms\": 300}"

# 2. 输入消息
echo "2. 输入消息..."
python3 scripts/app_controller.py "{\"action\": \"type\", \"text\": \"$MESSAGE\"}"

# 3. 发送
echo "3. 发送..."
python3 scripts/app_controller.py '{"action": "key", "key": "return"}'

echo ""
echo "✅ 消息已发送"
