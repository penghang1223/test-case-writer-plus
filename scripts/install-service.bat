@echo off
chcp 65001
echo 安装 cc-connect 为 Windows 服务...

sc create "CCConnectService" binPath= "C:\Users\admin\Desktop\test-case-writer-plus\scripts\cc-connect-service.bat" start= auto
sc description "CCConnectService" "cc-connect 服务，用于连接飞书机器人和 Claude Code"
sc start "CCConnectService"

echo 服务安装完成！
pause