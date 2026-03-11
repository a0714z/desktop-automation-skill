# AppleScript Examples for Common Tasks

## Application Control

### Launch App
```applescript
tell application "WeChat" to activate
```

### Check if App is Running
```applescript
tell application "System Events"
    set wechatRunning to (name of processes) contains "WeChat"
end tell
```

### Quit App
```applescript
tell application "WeChat" to quit
```

## Window Management

### Get All Windows
```applescript
tell application "System Events"
    tell process "WeChat"
        set windowList to name of every window
    end tell
end tell
```

### Focus Specific Window
```applescript
tell application "System Events"
    tell process "WeChat"
        set frontmost to true
        click window 1
    end tell
end tell
```

## UI Interaction

### Click at Coordinates
```applescript
tell application "System Events"
    tell process "WeChat"
        click at {500, 300}
    end tell
end tell
```

### Type Text
```applescript
tell application "System Events"
    keystroke "Hello World"
end tell
```

### Press Key Combination
```applescript
-- Command+1
tell application "System Events"
    key code 18 using command down
end tell

-- Command+Tab
tell application "System Events"
    key down command
    key code 48
    key up command
end tell
```

### Click Menu Item
```applescript
tell application "System Events"
    tell process "WeChat"
        click menu item "Preferences..." of menu "WeChat" of menu bar 1
    end tell
end tell
```

## Screen Capture

### Full Screen (built-in)
```bash
screencapture -x ~/Desktop/screenshot.png
```

### Interactive Window Selection
```bash
screencapture -iw ~/Desktop/window.png
```

### Specific Window by ID
```applescript
do shell script "screencapture -l$(osascript -e 'tell app \"WeChat\" to id of window 1') ~/Desktop/wechat.png"
```
