#!/bin/bash
# copy_paste.sh - 复制粘贴操作示例

cd "$(dirname "$0")/.."

# 配置：根据实际情况修改这些坐标
SOURCE_X=800
SOURCE_Y=600
TARGET_X=1000
TARGET_Y=600

echo "复制粘贴操作"
echo "============="
echo ""

# 1. 点击源位置
echo "1. 点击源位置..."
python3 scripts/app_controller.py "{\"action\": \"click\", \"x_px\": $SOURCE_X, \"y_px\": $SOURCE_Y, \"delay_ms\": 200}"

# 2. 全选
echo "2. 全选..."
python3 scripts/app_controller.py '{"action": "key", "key": "a", "modifiers": ["cmd"]}'

# 3. 复制
echo "3. 复制..."
python3 scripts/app_controller.py '{"action": "key", "key": "c", "modifiers": ["cmd"], "delay_ms": 200}'

# 4. 点击目标位置
echo "4. 点击目标位置..."
python3 scripts/app_controller.py "{\"action\": \"click\", \"x_px\": $TARGET_X, \"y_px\": $TARGET_Y, \"delay_ms\": 200}"

# 5. 粘贴
echo "5. 粘贴..."
python3 scripts/app_controller.py '{"action": "key", "key": "v", "modifiers": ["cmd"]}'

echo ""
echo "✅ 复制粘贴完成"
