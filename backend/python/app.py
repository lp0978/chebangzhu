# -*- coding: utf-8 -*-
"""
车帮主官网后端主文件
使用Flask框架提供网站后端服务
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
import sqlite3
import os
from datetime import datetime

# 创建Flask应用实例
app = Flask(__name__, template_folder='../templates', static_folder='../static')

# 配置数据库路径
DATABASE = 'chebangzhu.db'

def init_db():
    """初始化数据库，创建联系表单数据表"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # 创建联系表单数据表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            company TEXT,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    """首页路由，返回首页HTML"""
    return render_template('index.html')

@app.route('/features')
def features():
    """产品功能页路由"""
    return render_template('features.html')

@app.route('/download')
def download():
    """下载中心页路由"""
    return render_template('download.html')

@app.route('/contact')
def contact():
    """联系我们页路由"""
    return render_template('contact.html')

@app.route('/api/contact', methods=['POST'])
def submit_contact():
    """处理联系表单提交的API接口"""
    try:
        # 获取表单数据
        data = request.get_json()
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        phone = data.get('phone', '').strip()
        company = data.get('company', '').strip()
        message = data.get('message', '').strip()
        
        # 验证必填字段
        if not name or not email or not message:
            return jsonify({
                'success': False,
                'message': '请填写所有必填字段'
            }), 400
        
        # 保存到数据库
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO contacts (name, email, phone, company, message)
            VALUES (?, ?, ?, ?, ?)
        ''', (name, email, phone, company, message))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': '提交成功！我们会尽快与您联系。'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': '提交失败，请稍后重试'
        }), 500

@app.route('/api/contacts')
def get_contacts():
    """获取联系记录列表的API接口（管理员用）"""
    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, name, email, phone, company, message, created_at
            FROM contacts
            ORDER BY created_at DESC
        ''')
        
        contacts = cursor.fetchall()
        conn.close()
        
        # 转换为字典格式
        result = []
        for contact in contacts:
            result.append({
                'id': contact[0],
                'name': contact[1],
                'email': contact[2],
                'phone': contact[3],
                'company': contact[4],
                'message': contact[5],
                'created_at': contact[6]
            })
        
        return jsonify({
            'success': True,
            'data': result
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': '获取数据失败'
        }), 500

@app.errorhandler(404)
def not_found(error):
    """404错误处理"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """500错误处理"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    # 初始化数据库
    init_db()
    
    # 启动Flask开发服务器
    print("🚀 车帮主官网启动中...")
    print("📱 访问地址: http://localhost:8080")
    print("🔧 开发模式已启用")
    
    app.run(debug=True, host='0.0.0.0', port=8080)
