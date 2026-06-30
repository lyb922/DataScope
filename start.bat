@echo off
chcp 65001 >nul
title DataScope - 数据分析平台

echo ========================================
echo   DataScope 数据分析平台 - 启动脚本
echo ========================================
echo.

:: 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请先安装Python 3.8+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

:: 检查依赖是否安装
echo [1/3] 检查依赖...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo [2/3] 首次运行，正在安装依赖...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [错误] 依赖安装失败，请检查网络连接
        pause
        exit /b 1
    )
) else (
    echo [2/3] 依赖已安装
)

:: 生成示例数据
if not exist "data\学生成绩数据.csv" (
    echo [3/3] 生成示例数据...
    python generate_sample_data.py
) else (
    echo [3/3] 示例数据已存在
)

:: 启动应用
echo.
echo ========================================
echo   启动成功！正在打开浏览器...
echo   访问地址: http://localhost:5000
echo ========================================
echo.
echo   按 Ctrl+C 可停止服务
echo ========================================
echo.

python app.py

pause
