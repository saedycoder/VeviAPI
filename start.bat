@echo off
echo ====================================
echo VeviFlow v3.0 启动脚本
echo ====================================
echo.

echo [1/3] 检查Python环境...
python --version
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo.
echo [2/3] 安装依赖包...
pip install -r requirements.txt

echo.
echo [3/3] 初始化数据库...
python init_db.py

echo.
echo ====================================
echo 启动 VeviFlow 服务器...
echo 访问地址: http://localhost:5060
echo ====================================
echo.

python main.py

pause
