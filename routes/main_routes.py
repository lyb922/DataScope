#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
主页路由
"""

from flask import render_template, redirect, url_for, session
from . import main

@main.route('/')
def index():
    """首页 - 直接跳转到上传页面"""
    return render_template('index.html')

@main.route('/dashboard')
def dashboard():
    """仪表盘"""
    return render_template('dashboard.html')
