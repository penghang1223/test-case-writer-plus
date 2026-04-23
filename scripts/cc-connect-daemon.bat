@echo off
chcp 65001
echo cc-connect 守护进程模式

cd /d "C:\Users\admin\Desktop\test-case-writer-plus"

:loop
echo [%date% %time%] 启动 cc-connect...
start /min cc-connect

echo [%date% %time%] 等待 8 分钟后检查进程状态...
timeout /t 480 /nobreak >nul

echo [%date% %time%] 检查 cc-connect 进程...
tasklist | findstr cc-connect.exe

if %errorlevel% equ 0 (
    echo [%date% %time%] cc-connect 正在运行，继续监控...
) else (
    echo [%date% %time%] cc-connect 未运行，重新启动...
    goto loop
)

goto loop