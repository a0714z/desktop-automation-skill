#!/bin/bash
# drag_sort.sh - 拖拽排序示例

cd "$(dirname "$0")/.."

# 配置：根据实际情况修改这些坐标
START_X=400
START_Y=300
END_X=400
END_Y=500
DURATION=0.5

echo "拖拽排序"
echo "========"
echo "从 ($START_X, $START_Y) 拖到 ($END_X, $END_Y)"
echo ""

# 执行拖拽
python3 scripts/app_controller.py "{
  \"action\": \"drag\",
  \"start_x_px\": $START_X,
  \"start_y_px\": $START_Y,
  \"end_x_px\": $END_X,
  \"end_y_px\": $END_Y,
  \"duration\": $DURATION
}"

echo ""
echo "✅ 拖拽完成"
