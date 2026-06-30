#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
DataScope - 数据分析与可视化平台
主程序入口
"""

import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# 初始化扩展
db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    """创建Flask应用"""
    app = Flask(__name__)

    # 加载配置
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///datascpe.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB
    app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'static', 'uploads')

    # 确保上传目录存在
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # 初始化扩展
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    # 注册蓝图
    from routes import register_blueprints
    register_blueprints(app)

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
