@echo off
chcp 65001
echo 停止 cc-connect...

taskkill /F /IM cc-connect.exe 2>nul
if %errorlevel% equ 0 (
    echo [成功] cc-connect 已停止
) else (
    echo [信息] cc-connect 未运行
)

pause