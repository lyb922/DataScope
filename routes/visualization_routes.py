#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
可视化路由
"""

import json
import pandas as pd
import numpy as np
from flask import render_template, request, jsonify, current_app
from flask_login import login_required, current_user
from . import visualization
from models import db, Dataset

@visualization.route('/<int:dataset_id>')
@login_required
def index(dataset_id):
    """可视化页面"""
    dataset = Dataset.query.get_or_404(dataset_id)
    if dataset.user_id != current_user.id:
        return jsonify({'error': '无权访问'}), 403

    # 读取列信息
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], dataset.filename)
    ext = dataset.filename.rsplit('.', 1)[1].lower()

    if ext == 'csv':
        df = pd.read_csv(filepath, nrows=5)
    elif ext in ['xlsx', 'xls']:
        df = pd.read_excel(filepath, nrows=5)
    elif ext == 'json':
        df = pd.read_json(filepath, nrows=5)
    elif ext == 'parquet':
        df = pd.read_parquet(filepath)

    columns = df.columns.tolist()
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()

    return render_template('visualization/index.html', dataset=dataset,
                         columns=columns, numeric_cols=numeric_cols,
                         categorical_cols=categorical_cols)

@visualization.route('/line/<int:dataset_id>', methods=['POST'])
@login_required
def line(dataset_id):
    """折线图数据"""
    try:
        dataset = Dataset.query.get_or_404(dataset_id)
        if dataset.user_id != current_user.id:
            return jsonify({'error': '无权访问'}), 403

        x_col = request.json.get('x')
        y_cols = request.json.get('y', [])

        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], dataset.filename)
        df = pd.read_csv(filepath)

        result = {
            'x': df[x_col].tolist() if x_col in df.columns else [],
            'series': []
        }

        for col in y_cols:
            if col in df.columns:
                result['series'].append({
                    'name': col,
                    'data': df[col].tolist()
                })

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@visualization.route('/bar/<int:dataset_id>', methods=['POST'])
@login_required
def bar(dataset_id):
    """柱状图数据"""
    try:
        dataset = Dataset.query.get_or_404(dataset_id)
        if dataset.user_id != current_user.id:
            return jsonify({'error': '无权访问'}), 403

        x_col = request.json.get('x')
        y_col = request.json.get('y')
        agg = request.json.get('agg', 'sum')

        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], dataset.filename)
        df = pd.read_csv(filepath)

        if agg == 'sum':
            grouped = df.groupby(x_col)[y_col].sum()
        elif agg == 'mean':
            grouped = df.groupby(x_col)[y_col].mean()
        elif agg == 'count':
            grouped = df.groupby(x_col)[y_col].count()
        else:
            grouped = df.groupby(x_col)[y_col].sum()

        result = {
            'labels': grouped.index.tolist(),
            'values': grouped.values.tolist()
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@visualization.route('/scatter/<int:dataset_id>', methods=['POST'])
@login_required
def scatter(dataset_id):
    """散点图数据"""
    try:
        dataset = Dataset.query.get_or_404(dataset_id)
        if dataset.user_id != current_user.id:
            return jsonify({'error': '无权访问'}), 403

        x_col = request.json.get('x')
        y_col = request.json.get('y')

        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], dataset.filename)
        df = pd.read_csv(filepath)

        result = {
            'x': df[x_col].tolist(),
            'y': df[y_col].tolist()
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@visualization.route('/pie/<int:dataset_id>', methods=['POST'])
@login_required
def pie(dataset_id):
    """饼图数据"""
    try:
        dataset = Dataset.query.get_or_404(dataset_id)
        if dataset.user_id != current_user.id:
            return jsonify({'error': '无权访问'}), 403

        column = request.json.get('column')
        top_n = request.json.get('top_n', 10)

        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], dataset.filename)
        df = pd.read_csv(filepath)

        value_counts = df[column].value_counts().head(top_n)

        result = {
            'labels': value_counts.index.tolist(),
            'values': value_counts.values.tolist()
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500
