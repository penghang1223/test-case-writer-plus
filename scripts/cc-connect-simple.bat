@echo off
chcp 65001

cd /d "C:\Users\admin\Desktop\test-case-writer-plus"

:: 检查 cc-connect 是否在运行
tasklist | findstr cc-connect.exe >nul
if %errorlevel% equ 0 (
    echo [%date% %time%] cc-connect 正在运行
    exit /b 0
)

echo [%date% %time%] cc-connect 未运行，启动中...
start /min cc-connect
echo [%date% %time%] cc-connect 已启动