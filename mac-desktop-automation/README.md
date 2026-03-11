# Mac Desktop Automation Skill

基于纯视觉驱动的 Mac 桌面自动化工具，通过截图分析和比例坐标实现精准点击、拖拽、输入等操作。

## ✨ 特性

- 🎯 **纯视觉驱动** - 基于屏幕截图分析，无需应用内嵌 API
- ⚡ **极速连招模式** - 支持连续操作不中断，最大化执行效率
- 🖱️ **精准点击** - 支持像素坐标和比例坐标两种模式
- 🖐️ **拖拽支持** - 窗口拖拽、滑块拖动、文本选择等
- ⌨️ **键盘输入** - 文本输入、快捷键、组合键
- 📜 **滚动操作** - 页面上下左右滚动
- 🎬 **截图捕获** - 全屏截图用于视觉分析

## 📋 环境要求

- macOS 系统
- [Hammerspoon](https://www.hammerspoon.org/) 已安装并运行
- 辅助功能权限已授予
- 屏幕录制权限已授予

### 安装 Hammerspoon

```bash
brew install --cask hammerspoon
```

启动后按 `Cmd+Alt+Ctrl+L` 打开控制台，确保运行正常。

## 🚀 快速开始

### 1. 截图获取当前状态

```bash
python3 scripts/capture_screen.py full
```

### 2. 执行点击操作

**使用像素坐标（推荐）：**
```bash
python3 scripts/app_controller.py '{"action": "click", "x_px": 1200, "y_px": 800}'
```

**使用比例坐标：**
```bash
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.625, "y_pct": 0.741}'
```

### 3. 拖拽窗口

```bash
python3 scripts/app_controller.py '{
  "action": "drag",
  "start_x_px": 600,
  "start_y_px": 150,
  "end_x_px": 400,
  "end_y_px": 100,
  "duration": 0.5
}'
```

### 4. 输入文本

```bash
python3 scripts/app_controller.py '{"action": "type", "text": "Hello World"}'
```

### 5. 快捷键

```bash
# 单键
python3 scripts/app_controller.py '{"action": "key", "key": "return"}'

# 组合键 (Cmd+C)
python3 scripts/app_controller.py '{"action": "key", "key": "c", "modifiers": ["cmd"]}'
```

## 📚 完整 API 文档

详见 [SKILL.md](./SKILL.md) 获取完整的动作参数说明和高级用法。

## 🔧 调试工具

### 获取鼠标坐标

**单次获取：**
```bash
python3 scripts/get_cursor_pos.py
```

**连续获取（实时显示）：**
```bash
python3 scripts/get_cursor_pos.py --continuous
```

移动鼠标时会实时更新坐标，按 `Ctrl+C` 退出。

## 📂 项目结构

```
.
├── SKILL.md                 # 完整技能文档
├── README.md               # 本文件
├── scripts/                # 核心脚本
│   ├── app_controller.py   # 动作执行控制器
│   ├── capture_screen.py   # 屏幕截图
│   ├── get_cursor_pos.py   # 鼠标坐标获取
│   └── ...
├── examples/               # 使用示例
│   ├── send_message.sh     # 发送消息示例
│   ├── copy_paste.sh       # 复制粘贴示例
│   ├── drag_sort.sh        # 拖拽排序示例
│   └── scroll_page.sh      # 滚动页面示例
└── references/             # 参考资料
```

## 🎯 使用示例

### 示例 1：打开应用并搜索

```bash
# 截图获取当前状态
python3 scripts/capture_screen.py full

# 点击应用图标
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.350, "y_pct": 0.960}'

# 等待应用加载
python3 scripts/app_controller.py '{"action": "wait", "wait_ms": 1000}'

# 点击搜索框
python3 scripts/app_controller.py '{"action": "click", "x_pct": 0.500, "y_pct": 0.100}'

# 输入搜索内容
python3 scripts/app_controller.py '{"action": "type", "text": "搜索关键词"}'

# 按回车确认
python3 scripts/app_controller.py '{"action": "key", "key": "return"}'
```

### 示例 2：拖拽文件

```bash
# 从 (500, 500) 拖拽到 (800, 600)
python3 scripts/app_controller.py '{
  "action": "drag",
  "start_x_px": 500,
  "start_y_px": 500,
  "end_x_px": 800,
  "end_y_px": 600,
  "duration": 0.5
}'
```

### 示例 3：滚动页面

```bash
# 向下滚动 5 行
python3 scripts/app_controller.py '{"action": "scroll", "direction": "down", "amount": 5}'
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

---

**Made with ❤️ for macOS automation**
