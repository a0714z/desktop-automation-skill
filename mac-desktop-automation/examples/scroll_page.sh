#!/bin/bash
# scroll_page.sh - 滚动浏览页面示例

cd "$(dirname "$0")/.."

# 配置
SCROLL_TIMES=10
SCROLL_AMOUNT=5
WAIT_MS=1000

echo "页面滚动浏览"
echo "============"
echo "滚动次数: $SCROLL_TIMES"
echo "每次滚动: $SCROLL_AMOUNT 行"
echo "间隔等待: $WAIT_MS ms"
echo ""

# 滚动循环
for i in $(seq 1 $SCROLL_TIMES); do
    echo "滚动第 $i / $SCROLL_TIMES 次"
    python3 scripts/app_controller.py "{\"action\": \"scroll\", \"direction\": \"down\", \"amount\": $SCROLL_AMOUNT}"
    python3 scripts/app_controller.py "{\"action\": \"wait\", \"wait_ms\": $WAIT_MS}"
done

echo ""
echo "✅ 滚动完成"
