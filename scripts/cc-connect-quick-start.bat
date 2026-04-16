@echo off
chcp 65001
echo ========================================
echo cc-connect 快速启动脚本
echo ========================================

cd /d "C:\Users\admin\Desktop\test-case-writer-plus"

echo.
echo 1. 检查 cc-connect 安装...
where cc-connect >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] cc-connect 未安装，请先运行: npm install -g cc-connect
    pause
    exit /b 1
)
echo [成功] cc-connect 已安装

echo.
echo 2. 检查配置文件...
if not exist "C:\Users\admin\.cc-connect\config.toml" (
    echo [错误] 配置文件不存在，请先创建配置
    pause
    exit /b 1
)
echo [成功] 配置文件存在

echo.
echo 3. 启动 cc-connect...
echo ========================================
echo 飞书机器人命令列表:
echo   /help - 显示帮助信息
echo   /new - 开始新会话
echo   /list - 列出所有会话
echo   /dir - 显示当前目录
echo   /model - 列出可用模型
echo ========================================
echo.

cc-connect

pause