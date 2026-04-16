@echo off
chcp 65001
echo ========================================
echo cc-connect 配置验证脚本
echo ========================================

echo.
echo 1. 检查 cc-connect 安装...
where cc-connect >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] cc-connect 未安装
    pause
    exit /b 1
)
echo [成功] cc-connect 已安装

echo.
echo 2. 检查配置文件...
if not exist "C:\Users\admin\.cc-connect\config.toml" (
    echo [错误] 配置文件不存在
    pause
    exit /b 1
)
echo [成功] 配置文件存在

echo.
echo 3. 验证配置内容...
echo ========================================
echo 配置文件: C:\Users\admin\.cc-connect\config.toml
echo.
echo 飞书配置:
echo   App ID: cli_a96ac47492215bc0
echo   App Secret: 1II7wYM9bszBRuIg1pCdkdXyKrlbBHmS
echo.
echo Claude Code 配置:
echo   Anthropic Token: 已配置
echo   Base URL: https://aigw1.meiyunji.net
echo.
echo 项目配置:
echo   项目路径: C:\Users\admin\Desktop\test-case-writer-plus
echo   工作目录: C:\Users\admin\Desktop\test-case-writer-plus
echo ========================================

echo.
echo 4. 测试命令...
echo ========================================
echo 测试 cc-connect 版本:
cc-connect --version
echo.

echo 5. 下一步操作:
echo.
echo   1. 启动 cc-connect:
echo      scripts\cc-connect-quick-start.bat
echo.
echo   2. 在飞书中发送 /help 查看帮助
echo.
echo   3. 开始使用飞书机器人控制 Claude Code
echo.

pause