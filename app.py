#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
DataScope - 数据分析与可视化平台
主程序入口
"""

import os
import uuid
from flask import Flask, session, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# 初始化扩展
db = SQLAlchemy()

def create_app():
    """创建Flask应用"""
    app = Flask(__name__)

    # 加载配置
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'datascpe-secret-key-2024')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///datascpe.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB
    app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'static', 'uploads')

    # 确保上传目录存在
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # 初始化扩展
    db.init_app(app)

    # 注册蓝图
    from routes import register_blueprints
    register_blueprints(app)

    # 为匿名用户自动创建 session
    @app.before_request
    def ensure_user_id():
        if 'user_id' not in session:
            session['user_id'] = str(uuid.uuid4())
            session.permanent = True

    # 创建数据库表
    with app.app_context():
        db.create_all()

    return app

# 创建应用实例
app = create_app()

if __name__ == '__main__':
    import webbrowser
    import threading

    # 自动打开浏览器
    def open_browser():
        webbrowser.open('http://localhost:5000')

    threading.Timer(1.5, open_browser).start()

    print("\n" + "=" * 50)
    print("  DataScope 数据分析平台")
    print("  访问地址: http://localhost:5000")
    print("=" * 50 + "\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
