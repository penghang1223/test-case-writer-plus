@echo off
chcp 65001
echo cc-connect 进程监控脚本

:loop
echo [%date% %time%] 检查 cc-connect 进程...
tasklist | findstr cc-connect.exe

if %errorlevel% neq 0 (
    echo [%date% %time%] cc-connect 未运行，正在启动...
    start cc-connect
) else (
    echo [%date% %time%] cc-connect 正在运行
)

timeout /t 30 /nobreak >nul
goto loop