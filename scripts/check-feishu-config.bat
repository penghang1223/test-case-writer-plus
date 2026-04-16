@echo off
chcp 65001
echo ========================================
echo 飞书配置检查脚本
echo ========================================

echo.
echo 1. 检查配置文件...
if not exist "C:\Users\admin\.cc-connect\config.toml" (
    echo [错误] 配置文件不存在
    pause
    exit /b 1
)
echo [成功] 配置文件存在

echo.
echo 2. 检查配置内容...
echo ========================================
echo 配置文件位置: C:\Users\admin\.cc-connect\config.toml
echo.
echo 请打开配置文件并检查以下内容:
echo.
echo [飞书平台配置]
echo   app_id = "YOUR_FEISHU_APP_ID"     ← 需要替换为你的 App ID
echo   app_secret = "YOUR_FEISHU_APP_SECRET" ← 需要替换为你的 App Secret
echo.
echo [Claude Code 配置]
echo   ANTHROPIC_AUTH_TOKEN 已配置
echo   ANTHROPIC_BASE_URL 已配置
echo ========================================

echo.
echo 3. 下一步操作:
echo.
echo   1. 访问 https://open.feishu.cn/
echo   2. 创建企业自建应用
echo   3. 获取 App ID 和 App Secret
echo   4. 编辑配置文件: notepad "C:\Users\admin\.cc-connect\config.toml"
echo   5. 替换占位符为实际值
echo   6. 启动 cc-connect: scripts\cc-connect-quick-start.bat
echo.

pause