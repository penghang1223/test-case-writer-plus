@echo off
chcp 65001
echo cc-connect 稳定运行模式

cd /d "C:\Users\admin\Desktop\test-case-writer-plus"

:loop
echo [%date% %time%] 启动 cc-connect...
start /wait cc-connect

echo [%date% %time%] cc-connect 已停止，等待 10 秒后重新启动...
timeout /t 10 /nobreak >nul

goto loop