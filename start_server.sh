#!/bin/bash
# 车帮主官网启动脚本

echo "🚀 启动车帮主官网..."

# 进入项目目录
cd "$(dirname "$0")"

# 激活虚拟环境
source venv/bin/activate

# 启动Flask服务器
echo "📱 服务器启动中，请稍候..."
echo "🌐 访问地址: http://localhost:8080"
echo "⏹️  按 Ctrl+C 停止服务器"
echo ""

python backend/python/app.py
