@echo off
chcp 65001
echo 启动 cc-connect 服务模式...

cd /d "C:\Users\admin\Desktop\test-case-writer-plus"

:loop
echo [%date% %time%] 启动 cc-connect...
start /wait cc-connect

echo [%date% %time%] cc-connect 已停止，5秒后重新启动...
timeout /t 5 /nobreak >nul

goto loop