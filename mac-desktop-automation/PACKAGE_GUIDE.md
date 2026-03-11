# Mac Desktop Automation Skill - 打包与分发指南

## 能否打包给别人使用？

**答案：可以，但有条件**

这个 skill 可以打包分享，但接收方需要满足以下要求：

### 系统要求

1. **macOS 系统** - 必须使用 Mac 电脑（AppleScript 是 macOS 独有的）
2. **Python 3** - 需要安装 Python 3.x
3. **辅助功能权限** - 需要在系统设置中授权
4. **屏幕录制权限** - 如果使用截图功能

### 打包步骤

#### 方法 1：直接复制文件夹（推荐）

```bash
# 1. 将整个 skill 文件夹压缩
cd /Users/a1-6/.openclaw/workspace
zip -r mac-desktop-automation.skill.zip mac-desktop-automation/

# 2. 发送 zip 文件给对方

# 3. 对方解压到他们的 OpenClaw workspace
unzip mac-desktop-automation.skill.zip -d ~/.openclaw/workspace/
```

#### 方法 2：创建可安装的 Skill 包

```bash
# 创建标准 skill 结构
mkdir -p mac-desktop-automation-package/{scripts,references}

# 复制必要文件
cp mac-desktop-automation/SKILL.md mac-desktop-automation-package/
cp mac-desktop-automation/scripts/*.py mac-desktop-automation-package/scripts/
cp mac-desktop-automation/references/* mac-desktop-automation-package/references/ 2>/dev/null || true

# 创建安装说明
cat > mac-desktop-automation-package/README.md << 'EOF'
# Mac Desktop Automation Skill

## 安装步骤

1. 将此文件夹复制到你的 OpenClaw workspace:
   ```bash
   cp -r mac-desktop-automation-package ~/.openclaw/workspace/mac-desktop-automation
   ```

2. 授予必要的系统权限:
   - 打开 系统设置 > 隐私与安全 > 辅助功能
   - 添加并启用你的终端应用（Terminal/iTerm2）
   - 同样添加 屏幕录制 权限

3. 测试运行:
   ```bash
   cd ~/.openclaw/workspace/mac-desktop-automation
   python3 scripts/wechat_core_v2.py info
   ```

## 依赖

- macOS 10.14 或更高版本
- Python 3.7+
- 无需额外 pip 包（只使用标准库）
EOF

# 打包
zip -r mac-desktop-automation-skill.zip mac-desktop-automation-package/
```

### 接收方安装指南

#### 第一步：复制文件

```bash
# 解压到 OpenClaw workspace
cd ~/.openclaw/workspace
unzip ~/Downloads/mac-desktop-automation.skill.zip
```

#### 第二步：授予系统权限（关键！）

1. **辅助功能权限**:
   - 打开 `系统设置` → `隐私与安全` → `辅助功能`
   - 点击 `+` 按钮
   - 添加 `终端` (Terminal.app) 或你使用的终端模拟器
   - 确保开关已启用 ✅

2. **屏幕录制权限**:
   - 打开 `系统设置` → `隐私与安全` → `屏幕录制`
   - 添加 `终端` 应用
   - 启用开关 ✅

3. **自动化权限**:
   - 首次运行时，系统会弹出提示
   - 点击 `允许` 或 `始终允许`

#### 第三步：验证安装

```bash
cd ~/.openclaw/workspace/mac-desktop-automation

# 测试基础功能
python3 scripts/app_controller.py list

# 测试 WeChat 功能（如果安装了微信）
python3 scripts/wechat_core_v2.py info
```

### 注意事项

#### 坐标适配问题

⚠️ **重要**: 脚本中的点击坐标是基于特定屏幕分辨率编写的。

如果你的屏幕分辨率不同，需要调整坐标：

```python
# 在 wechat_core_v2.py 中修改这些坐标
input_x=1160, input_y=820  # 输入框位置
click at {535, 250}         # 侧边栏位置
```

**如何找到正确的坐标：**

```bash
# 方法 1：使用屏幕截图工具查看
# 方法 2：临时添加调试代码
osascript -e 'tell application "System Events" to get position of window 1 of process "WeChat"'
```

#### 微信版本差异

不同版本的微信可能有不同的 UI 布局：
- 微信 3.x 和 4.x 界面可能不同
- 中文版和国际版可能有差异
- 深色模式可能影响元素识别

#### 安全考虑

分享此 skill 时请注意：
- 它包含系统级控制权限
- 可以模拟键盘输入和鼠标点击
- 建议只分享给信任的人
- 不要在公共仓库中包含敏感信息

### 高级：创建安装脚本

可以创建一个自动化的安装脚本：

```bash
#!/bin/bash
# install.sh

echo "🚀 Installing Mac Desktop Automation Skill..."

# Check macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ Error: This skill requires macOS"
    exit 1
fi

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is required"
    exit 1
fi

# Copy files
WORKSPACE="${HOME}/.openclaw/workspace"
mkdir -p "$WORKSPACE"
cp -r mac-desktop-automation "$WORKSPACE/"

echo "✅ Files copied to $WORKSPACE/mac-desktop-automation"

echo ""
echo "⚠️  IMPORTANT: You need to grant system permissions:"
echo "   1. Open: System Settings > Privacy & Security > Accessibility"
echo "   2. Add your terminal app and enable it"
echo "   3. Also grant Screen Recording permission"
echo ""
echo "📖 See README.md for detailed instructions"
```

### 分发渠道建议

1. **私人分享**: 通过加密邮件或安全文件传输
2. **团队内部**: 放在私有 Git 仓库
3. **公开分享**: 创建 GitHub Gist 或公开仓库（移除敏感信息）

### 许可证建议

如果是原创 skill，建议添加许可证：

```
MIT License

Copyright (c) 2024 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 总结

| 项目 | 状态 |
|------|------|
| 可以打包 | ✅ 是 |
| 跨平台 | ❌ 仅限 macOS |
| 需要权限 | ✅ 辅助功能 + 屏幕录制 |
| 易于安装 | ⚠️ 需要手动配置权限 |
| 坐标适配 | ⚠️ 可能需要根据分辨率调整 |
