---
name: mac-desktop-automation
description: 纯视觉驱动的 Mac 桌面自动化工具。必须通过 capture_screen 截图，计算目标 x_pct 和 y_pct 比例，并调用 execute_hs_action 执行精准点击。
---

# Mac Desktop Automation

**⚡️ PURE VISION-DRIVEN + HIGH-SPEED COMBO MODE ⚡️**

This skill operates through visual perception and ratio-based physical actions at maximum speed.
NO native app commands. NO shortcuts. NO unnecessary verification screenshots. Just see, calculate, click, click, click!

---

## 🎯 核心执行法则（极速连招模式）

### 1. 按需截图（视觉索敌）

**只有在以下情况才调用 capture_screen：**

- 任务刚开始，需要了解当前界面状态
- 界面发生了大变化，需要寻找新的交互目标坐标
- 不确定当前状态，需要重新定位

```bash
python3 scripts/capture_screen.py full
```

**不需要截图的情况：**

- 连续点击同一区域的不同元素
- 输入文字后立即按回车/确认
- 已知坐标的连续操作

### 2. 坐标计算（支持两种模式）

#### 模式 A：像素坐标（推荐，更准确）

直接使用屏幕像素坐标，精度更高。

```bash
python3 scripts/app_controller.py '{"action": "click", "x_px": 1200, "y_px": 800}'
```

**坐标系说明：**
- 基于屏幕实际像素分辨率
- 左上角为原点 (0, 0)
- 示例：1920x1080 屏幕的中心 = (960, 540)

#### 模式 B：比例坐标（兼容旧版）

使用相对于屏幕大小的比例坐标（范围 **0.000 到 1.000**）。

```bash
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.625, "y_pct": 0.741}'
```

**坐标系说明：**
- X轴：0.000 = 最左边缘，1.000 = 最右边缘
- Y轴：0.000 = 最上边缘，1.000 = 最下边缘
- 示例：屏幕正中心 = (0.500, 0.500)

#### 微调偏移量

两种模式都支持 `offset_x` 和 `offset_y` 进行微调：

```bash
# 像素坐标 + 偏移
python3 scripts/app_controller.py '{"action": "click", "x_px": 1200, "y_px": 800, "offset_x": 10, "offset_y": -5}'

# 比例坐标 + 偏移（偏移量为像素值）
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.5, "y_pct": 0.5, "offset_x": 20, "offset_y": -10}'
```

### 3. 无缝执行（取消验证）

调用 execute_hs_action 发出动作。**默认动作 100% 成功！**

```bash
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.350, "y_pct": 0.960}'
```

**⚠️ 极其重要：**

- **绝对不允许**仅仅为了"验证点击结果"而重新截图！
- 相信 Hammerspoon 的执行能力
- 只有出现明显异常或需要新坐标时才截图

### 4. 盲操连招

如果连续动作不需要新的视觉坐标，**直接连续调用 execute_hs_action**，中间绝不插入任何截图动作。

**连招示例：**

```bash
# 点击搜索框
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.500, "y_pct": 0.150}'

# 立即输入文字（不截图验证）
python3 scripts/app_controller.py '{"action": "type", "text": "周杰伦"}'

# 立即点击搜索按钮（不截图验证）
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.550, "y_pct": 0.150}'
```

### 5. 竣工汇报

**在所有连招动作全部执行完毕后，必须进行最后一次全屏截图，并将最终的截图画面作为结果发送给用户查看。**

这是任务完成的标志，让用户直观看到操作结果：

```bash
# 所有动作执行完成后，最后一步必须截图
python3 scripts/capture_screen.py full
```

**竣工汇报原则：**
- ✅ 每次任务结束前必须截图
- ✅ 将截图作为最终结果呈现给用户
- ✅ 让用户亲眼看到操作完成后的界面状态

---

## 📋 工具清单

### capture_screen

捕获全屏截图，返回 PNG 文件绝对路径。

**使用时机**：按需使用，非必须

**参数**：无

**命令**：

```bash
python3 scripts/capture_screen.py full
```

**返回值示例**：

```
/tmp/desktop_capture_20260302_181141.png
```

---

### execute_hs_action

通过 Hammerspoon 执行物理点击、键盘输入或快捷键。

**参数**（JSON 格式）：

| 字段 | 类型 | 必需 | 说明 |
|------|------|------|------|
| action | string | 是 | `"click"`、`"drag"`、`"scroll"`、`"wait"`、`"type"` 或 `"key"` |
| **坐标参数（二选一）** | | | |
| x_px | int | click时 | X轴像素坐标（推荐） |
| y_px | int | click时 | Y轴像素坐标（推荐） |
| x_pct | float | click时 | X轴比例，0.000 - 1.000 |
| y_pct | float | click时 | Y轴比例，0.000 - 1.000 |
| **微调参数** | | | |
| offset_x | int | 否 | X轴偏移量（像素，默认 0） |
| offset_y | int | 否 | Y轴偏移量（像素，默认 0） |
| **其他参数** | | | |
| text | string | type时 | 要输入的文本 |
| key | string | key时 | 要按的键名（如 `"return"`、`"escape"`、`"c"`） |
| modifiers | array | 否 | 修饰键数组，如 `["cmd"]`、`["cmd", "shift"]` |
| **拖拽参数** | | | |
| start_x_px / start_y_px | int | drag时 | 起始像素坐标 |
| start_x_pct / start_y_pct | float | drag时 | 起始比例坐标 |
| end_x_px / end_y_px | int | drag时 | 结束像素坐标 |
| end_x_pct / end_y_pct | float | drag时 | 结束比例坐标 |
| duration | float | 否 | 拖拽持续时间（秒，默认 0.5） |
| **滚动参数** | | | |
| direction | string | scroll时 | 滚动方向：`"up"`、`"down"`、`"left"`、`"right"` |
| amount | int | 否 | 滚动量（默认 3） |
| **等待参数** | | | |
| wait_ms | int | wait时 | 等待毫秒数 |
| **其他参数** | | | |
| delay_ms | int | 否 | 执行后等待的毫秒数（默认 0） |
| verify | bool | 否 | 执行后是否截图验证（默认 false） |
| max_retries | int | 否 | 失败时的最大重试次数（默认 1） |
| retry_delay_ms | int | 否 | 重试间隔毫秒数（默认 500） |

**点击命令**（像素坐标 - 推荐）：

```bash
python3 scripts/app_controller.py '{"action": "click", "x_px": 1200, "y_px": 800}'
```

**点击命令**（比例坐标）：

```bash
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.350, "y_pct": 0.960}'
```

**点击命令**（带偏移微调）：

```bash
python3 scripts/app_controller.py '{"action": "click", "x_px": 1200, "y_px": 800, "offset_x": 10, "offset_y": -5}'
```

**拖拽命令**：

```bash
# 拖拽从 (500, 500) 到 (800, 600)
python3 scripts/app_controller.py '{
  "action": "drag",
  "start_x_px": 500,
  "start_y_px": 500,
  "end_x_px": 800,
  "end_y_px": 600
}'
```

**滚动命令**：

```bash
# 向下滚动 5 行
python3 scripts/app_controller.py '{"action": "scroll", "direction": "down", "amount": 5}'

# 向右滚动
python3 scripts/app_controller.py '{"action": "scroll", "direction": "right", "amount": 3}'
```

**等待命令**：

```bash
# 等待 2 秒
python3 scripts/app_controller.py '{"action": "wait", "wait_ms": 2000}'
```

**输入命令**：

```bash
python3 scripts/app_controller.py '{"action": "type", "text": "Hello World"}'
```

**快捷键命令**：

```bash
# 单键
python3 scripts/app_controller.py '{"action": "key", "key": "return"}'

# 组合键 (Cmd+C)
python3 scripts/app_controller.py '{"action": "key", "key": "c", "modifiers": ["cmd"]}'

# 组合键 (Cmd+Shift+4)
python3 scripts/app_controller.py '{"action": "key", "key": "4", "modifiers": ["cmd", "shift"]}'
```

**带延迟的命令**（点击后等待 500ms）：

```bash
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.500, "y_pct": 0.500, "delay_ms": 500}'
```

**带验证截图的命令**：

```bash
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.500, "y_pct": 0.500, "verify": true}'
```

**带重试机制的命令**（失败时重试 3 次，间隔 1 秒）：

```bash
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.500, "y_pct": 0.500, "max_retries": 3, "retry_delay_ms": 1000}'
```

**返回值**（JSON 格式）：

```json
{
  "success": true,
  "action": "click",
  "message": "Successfully clicked at X: 1200, Y: 800",
  "attempt": 1,
  "coord_type": "pixel",
  "final_x": 1200,
  "final_y": 800,
  "delay_ms": 0,
  "verify_screenshot": "/tmp/hs_verify_20250310_120000.png"
}
```

**失败时返回值**：

```json
{
  "success": false,
  "action": "click",
  "message": "Failed to execute click command (exit code: 256)",
  "attempt": 3,
  "error_screenshot": "/tmp/hs_verify_20250310_120005.png",
  "will_retry": false,
  "max_retries_reached": true,
  "previous_attempts": { ... }
}
```

---

## 🔥 极速工作流程

### 单目标操作

```
screenshot → analyze → click → done
(只在开始时截图一次)
```

### 连招操作（推荐）

```
screenshot → analyze → click → type → key → click → done
(只在开始时截图一次，后续全部盲操)
```

### 带验证的连招（关键节点）

```
screenshot → analyze → click(verify=true) → type → key → click → done
(关键节点验证，其他盲操)
```

---

## 💡 实战示例

**任务**：打开应用 → 点击搜索框 → 输入内容 → 按回车搜索

```bash
# Step 1: 截图获取当前状态（仅此一次）
python3 scripts/capture_screen.py full

# Step 2: 分析并点击应用图标
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.350, "y_pct": 0.960}'

# Step 3: 【盲操】点击搜索框（基于相对位置估算）
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.500, "y_pct": 0.100}'

# Step 4: 【盲操】输入搜索内容
python3 scripts/app_controller.py '{"action": "type", "text": "搜索关键词"}'

# Step 5: 【盲操】按回车确认
python3 scripts/app_controller.py '{"action": "key", "key": "return"}'

# 完成！全程只截图一次，执行效率最大化
```

**带延迟的连招示例**：

```bash
# 点击后等待应用加载（500ms）
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.500, "y_pct": 0.500, "delay_ms": 500}'

# 然后输入内容
python3 scripts/app_controller.py '{"action": "type", "text": "Hello"}'
```

**带验证的示例**（关键节点验证）：

```bash
# 点击关键按钮后验证
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.500, "y_pct": 0.500, "verify": true}'

# 其他操作继续盲操
python3 scripts/app_controller.py '{"action": "type", "text": "继续操作"}'
```

**带重试的示例**（网络操作等不稳定场景）：

```bash
# 点击可能失败的按钮，失败时重试 3 次
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.500, "y_pct": 0.500, "max_retries": 3, "retry_delay_ms": 1000}'
```

**拖拽示例**（拖动滑块、选择文本等）：

```bash
# 从 (500, 500) 拖拽到 (800, 500)，持续 0.5 秒
python3 scripts/app_controller.py '{
  "action": "drag",
  "start_x_px": 500,
  "start_y_px": 500,
  "end_x_px": 800,
  "end_y_px": 500,
  "duration": 0.5
}'
```

**滚动示例**（浏览长页面）：

```bash
# 向下滚动 5 行
python3 scripts/app_controller.py '{"action": "scroll", "direction": "down", "amount": 5}'

# 等待页面加载
python3 scripts/app_controller.py '{"action": "wait", "wait_ms": 1000}'

# 继续向下滚动
python3 scripts/app_controller.py '{"action": "scroll", "direction": "down", "amount": 3}'
```

---

## ⌨️ 支持的按键名称

常用按键：
- `"return"` / `"enter"` - 回车
- `"escape"` / `"esc"` - ESC
- `"space"` - 空格
- `"tab"` - Tab
- `"delete"` / `"backspace"` - 退格
- `"left"`、`"right"`、`"up"`、`"down"` - 方向键
- `"home"`、`"end"`、`"pageup"`、`"pagedown"`
- `"f1"` ~ `"f20"` - 功能键
- 字母数字直接写 `"a"`、`"1"` 等

常用修饰键：
- `"cmd"` / `"command"` - ⌘
- `"ctrl"` / `"control"` - ⌃
- `"alt"` / `"option"` - ⌥
- `"shift"` - ⇧

---

## 🐛 调试与错误处理

### 自动错误截图

当动作执行失败时，会自动截图保存到 `/tmp/hs_verify_YYYYMMDD_HHMMSS.png`，方便排查问题。

### 重试机制

对于不稳定的操作（如网络加载），可以启用重试：

```bash
python3 scripts/app_controller.py '{
  "action": "click",
  "x_pct": 0.500,
  "y_pct": 0.500,
  "max_retries": 3,
  "retry_delay_ms": 1000
}'
```

### 验证截图

关键节点可以选择性截图验证：

```bash
python3 scripts/app_controller.py '{
  "action": "click",
  "x_pct": 0.500,
  "y_pct": 0.500,
  "verify": true
}'
```

---

## ⚠️ 禁止事项

❌ **禁止每步操作后都截图验证**  
❌ **禁止使用 AppleScript 或 osascript 打开应用**  
❌ **禁止假设任何元素的固定像素坐标**

---

## ✅ 必须遵守

✅ **只在必要时截图（视觉索敌）**  
✅ **所有点击必须使用比例坐标 (0.000-1.000)**  
✅ **连招时连续执行，不插入验证截图**  
✅ **默认每次点击 100% 成功**  
✅ **基于实际看到的截图进行分析**

---

## 🛠️ 调试工具

### 获取鼠标坐标

**单次获取当前位置：**

```bash
python3 scripts/get_cursor_pos.py
```

输出示例：
```
屏幕分辨率: 1512 x 982
==================================================
像素坐标: X=1141, Y=735
比例坐标: X=0.755, Y=0.748
--------------------------------------------------
JSON 格式:
  像素: {"x_px": 1141, "y_px": 735}
  比例: {"x_pct": 0.755, "y_pct": 0.748}
```

**连续获取（实时显示）：**

```bash
python3 scripts/get_cursor_pos.py --continuous
```

移动鼠标时会实时更新坐标，按 `Ctrl+C` 退出。

---

## 📚 示例库

查看 `examples/` 目录获取完整场景示例：

| 示例 | 说明 |
|------|------|
| `send_message.sh` | 发送消息到聊天窗口 |
| `copy_paste.sh` | 复制粘贴操作 |
| `scroll_page.sh` | 滚动浏览长页面 |
| `drag_sort.sh` | 拖拽排序 |

使用方法：

```bash
cd examples
./send_message.sh "你好，这是测试消息"
```

---

## 🔧 环境要求

- Hammerspoon 已安装并运行 (`/usr/local/bin/hs`)
- 辅助功能权限已授予
- 屏幕录制权限已授予

---

**记住：快、准、狠。截图只为索敌，不为验证。连招一气呵成！** ⚡️
