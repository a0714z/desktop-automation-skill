# Mac Desktop Automation 示例库

这里收集了各种常见场景的自动化示例。

## 快速开始

1. 首先获取坐标：`python3 ../scripts/get_cursor_pos.py`
2. 根据场景选择示例
3. 修改坐标后执行

---

## 示例列表

### 1. 基础点击

```bash
# 简单点击
python3 ../scripts/app_controller.py '{"action": "click", "x_px": 1200, "y_px": 800}'

# 点击后等待
python3 ../scripts/app_controller.py '{"action": "click", "x_px": 1200, "y_px": 800, "delay_ms": 500}'

# 点击并验证
python3 ../scripts/app_controller.py '{"action": "click", "x_px": 1200, "y_px": 800, "verify": true}'
```

### 2. 输入文字

```bash
# 点击输入框 → 输入文字 → 按回车
python3 ../scripts/app_controller.py '{"action": "click", "x_px": 1200, "y_px": 800}'
python3 ../scripts/app_controller.py '{"action": "type", "text": "要输入的内容"}'
python3 ../scripts/app_controller.py '{"action": "key", "key": "return"}'
```

### 3. 快捷键操作

```bash
# 复制
python3 ../scripts/app_controller.py '{"action": "key", "key": "c", "modifiers": ["cmd"]}'

# 粘贴
python3 ../scripts/app_controller.py '{"action": "key", "key": "v", "modifiers": ["cmd"]}'

# 全选
python3 ../scripts/app_controller.py '{"action": "key", "key": "a", "modifiers": ["cmd"]}'

# 截图 (Cmd+Shift+4)
python3 ../scripts/app_controller.py '{"action": "key", "key": "4", "modifiers": ["cmd", "shift"]}'
```

### 4. 拖拽操作

```bash
# 拖动滑块
python3 ../scripts/app_controller.py '{
  "action": "drag",
  "start_x_px": 500,
  "start_y_px": 500,
  "end_x_px": 800,
  "end_y_px": 500,
  "duration": 0.5
}'
```

### 5. 滚动页面

```bash
# 向下滚动 5 行
python3 ../scripts/app_controller.py '{"action": "scroll", "direction": "down", "amount": 5}'

# 等待加载
python3 ../scripts/app_controller.py '{"action": "wait", "wait_ms": 1000}'

# 继续滚动
python3 ../scripts/app_controller.py '{"action": "scroll", "direction": "down", "amount": 3}'
```

---

## 完整场景示例

### 场景 1：发送消息

```bash
#!/bin/bash
# send_message.sh - 发送消息到当前聊天窗口

MESSAGE="你好，这是自动发送的消息"

# 1. 点击输入框（根据实际位置修改坐标）
python3 ../scripts/app_controller.py '{"action": "click", "x_px": 1200, "y_px": 900}'

# 2. 输入消息
python3 ../scripts/app_controller.py "{\"action\": \"type\", \"text\": \"$MESSAGE\"}"

# 3. 发送
python3 ../scripts/app_controller.py '{"action": "key", "key": "return"}'

echo "消息已发送"
```

### 场景 2：复制粘贴操作

```bash
#!/bin/bash
# copy_paste.sh - 复制粘贴示例

# 1. 点击要复制的文本位置
python3 ../scripts/app_controller.py '{"action": "click", "x_px": 800, "y_px": 600}'

# 2. 全选
python3 ../scripts/app_controller.py '{"action": "key", "key": "a", "modifiers": ["cmd"]}'

# 3. 复制
python3 ../scripts/app_controller.py '{"action": "key", "key": "c", "modifiers": ["cmd"]}'

# 4. 点击目标位置
python3 ../scripts/app_controller.py '{"action": "click", "x_px": 1000, "y_px": 600}'

# 5. 粘贴
python3 ../scripts/app_controller.py '{"action": "key", "key": "v", "modifiers": ["cmd"]}'

echo "复制粘贴完成"
```

### 场景 3：滚动浏览长页面

```bash
#!/bin/bash
# scroll_page.sh - 滚动浏览页面

# 滚动 10 次，每次间隔 1 秒
for i in {1..10}; do
    echo "滚动第 $i 次"
    python3 ../scripts/app_controller.py '{"action": "scroll", "direction": "down", "amount": 5}'
    python3 ../scripts/app_controller.py '{"action": "wait", "wait_ms": 1000}'
done

echo "滚动完成"
```

### 场景 4：拖拽排序

```bash
#!/bin/bash
# drag_sort.sh - 拖拽排序示例

# 将项目从位置 A 拖到位置 B
python3 ../scripts/app_controller.py '{
  "action": "drag",
  "start_x_px": 400,
  "start_y_px": 300,
  "end_x_px": 400,
  "end_y_px": 500,
  "duration": 0.5
}'

echo "拖拽完成"
```

---

## 调试技巧

### 1. 获取准确坐标

```bash
# 单次获取
python3 ../scripts/get_cursor_pos.py

# 连续获取（移动鼠标时实时显示）
python3 ../scripts/get_cursor_pos.py --continuous
```

### 2. 验证操作结果

```bash
# 点击后自动截图验证
python3 ../scripts/app_controller.py '{
  "action": "click",
  "x_px": 1200,
  "y_px": 800,
  "verify": true
}'
```

### 3. 失败重试

```bash
# 失败时自动重试 3 次
python3 ../scripts/app_controller.py '{
  "action": "click",
  "x_px": 1200,
  "y_px": 800,
  "max_retries": 3,
  "retry_delay_ms": 1000
}'
```

---

## 注意事项

1. **坐标准确性**：使用 `get_cursor_pos.py` 获取准确坐标
2. **延迟设置**：操作后适当添加 `delay_ms` 或 `wait`
3. **错误处理**：重要操作启用 `verify` 和 `max_retries`
4. **竣工截图**：任务完成后截图验证结果
