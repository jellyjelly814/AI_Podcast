@echo off
chcp 65001 >nul
title Jelly的AI果酱罐 - 本地服务器

echo.
echo ========================================
echo   🎙️  Jelly的AI果酱罐 - AI广播编辑器
echo ========================================
echo.

rem 检查Python是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 错误：未检测到Python
    echo.
    echo 💡 解决方案：
    echo    1. 请先安装Python 3.6或更高版本
    echo    2. 确保Python已添加到系统PATH
    echo    3. 重新运行此脚本
    echo.
    echo 🌐 Python下载地址：https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo ✅ Python已安装
echo 🚀 正在启动本地服务器...
echo.

rem 启动Python服务器
python start_server.py

echo.
echo 👋 服务器已关闭，感谢使用！
pause
