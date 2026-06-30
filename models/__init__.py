#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
DataScope 数据模型
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Dataset(db.Model):
    """数据集模型"""
    __tablename__ = 'datasets'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    filename = db.Column(db.String(500), nullable=False)
    rows = db.Column(db.Integer)
    columns = db.Column(db.Integer)
    file_size = db.Column(db.Integer)
    upload_time = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.String(100), nullable=False)  # Session ID
    analyses = db.relationship('Analysis', backref='dataset', lazy=True)

class Analysis(db.Model):
    """分析记录模型"""
    __tablename__ = 'analyses'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    analysis_type = db.Column(db.String(50))  # eda, ml, chart, etc.
    parameters = db.Column(db.Text)  # JSON格式参数
    result = db.Column(db.Text)  # JSON格式结果
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    dataset_id = db.Column(db.Integer, db.ForeignKey('datasets.id'), nullable=False)
