#!/bin/bash
echo "===================================="
echo "VeviFlow v3.0 启动脚本"
echo "===================================="
echo ""

echo "[1/3] 检查Python环境..."
python3 --version
if [ $? -ne 0 ]; then
    echo "错误: 未找到Python，请先安装Python 3.8+"
    exit 1
fi

echo ""
echo "[2/3] 安装依赖包..."
pip3 install -r requirements.txt

echo ""
echo "[3/3] 初始化数据库..."
python3 init_db.py

echo ""
echo "===================================="
echo "启动 VeviFlow 服务器..."
echo "访问地址: http://localhost:5060"
echo "===================================="
echo ""

python3 main.py
