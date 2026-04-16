@echo off
chcp 65001
echo cc-connect 自动重启脚本

cd /d "C:\Users\admin\Desktop\test-case-writer-plus"

:loop
echo [%date% %time%] 启动 cc-connect...
cc-connect

echo [%date% %time%] cc-connect 已停止，重新启动...
goto loop