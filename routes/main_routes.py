#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
主页路由
"""

from flask import render_template, redirect, url_for
from flask_login import login_required, current_user
from . import main

@main.route('/')
def index():
    """首页"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html')

@main.route('/dashboard')
@login_required
def dashboard():
    """仪表盘"""
    return render_template('dashboard.html')
