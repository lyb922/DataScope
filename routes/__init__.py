#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
DataScope 路由注册
"""

from flask import Blueprint

# 创建蓝图
main = Blueprint('main', __name__)
auth = Blueprint('auth', __name__, url_prefix='/auth')
data = Blueprint('data', __name__, url_prefix='/data')
analysis = Blueprint('analysis', __name__, url_prefix='/analysis')
visualization = Blueprint('visualization', __name__, url_prefix='/visualization')
export = Blueprint('export', __name__, url_prefix='/export')

def register_blueprints(app):
    """注册所有蓝图"""
    from . import main_routes, auth_routes, data_routes, analysis_routes, visualization_routes, export_routes

    app.register_blueprint(main)
    app.register_blueprint(auth)
    app.register_blueprint(data)
    app.register_blueprint(analysis)
    app.register_blueprint(visualization)
    app.register_blueprint(export)
