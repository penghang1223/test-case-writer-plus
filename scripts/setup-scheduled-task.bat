@echo off
chcp 65001
echo 设置 Windows 任务计划程序 - cc-connect 自动重启

cd /d "C:\Users\admin\Desktop\test-case-writer-plus"

echo 创建任务计划...
schtasks /create /tn "CCConnectAutoRestart" /tr "C:\Users\admin\Desktop\test-case-writer-plus\scripts\cc-connect-simple.bat" /sc minute /mo 5 /f

echo 启动任务计划...
schtasks /run /tn "CCConnectAutoRestart"

echo 任务计划已创建！
echo 每 5 分钟会自动检查并启动 cc-connect
pause