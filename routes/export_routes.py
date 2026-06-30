#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
导出路由
"""

import os
import pandas as pd
from flask import send_file, jsonify, current_app
from flask_login import login_required, current_user
from . import export
from models import Dataset

@export.route('/csv/<int:dataset_id>')
@login_required
def export_csv(dataset_id):
    """导出CSV"""
    try:
        dataset = Dataset.query.get_or_404(dataset_id)
        if dataset.user_id != current_user.id:
            return jsonify({'error': '无权访问'}), 403

        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], dataset.filename)

        return send_file(
            filepath,
            mimetype='text/csv',
            as_attachment=True,
            download_name=f'{dataset.name}.csv'
        )

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@export.route('/excel/<int:dataset_id>')
@login_required
def export_excel(dataset_id):
    """导出Excel"""
    try:
        dataset = Dataset.query.get_or_404(dataset_id)
        if dataset.user_id != current_user.id:
            return jsonify({'error': '无权访问'}), 403

        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], dataset.filename)
        ext = dataset.filename.rsplit('.', 1)[1].lower()

        if ext == 'csv':
            df = pd.read_csv(filepath)
        elif ext in ['xlsx', 'xls']:
            df = pd.read_excel(filepath)
        elif ext == 'json':
            df = pd.read_json(filepath)
        elif ext == 'parquet':
            df = pd.read_parquet(filepath)

        # 转换为Excel
        output = os.path.join(current_app.config['UPLOAD_FOLDER'], f'{dataset.name}.xlsx')
        df.to_excel(output, index=False)

        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=f'{dataset.name}.xlsx'
        )

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@export.route('/json/<int:dataset_id>')
@login_required
def export_json(dataset_id):
    """导出JSON"""
    try:
        dataset = Dataset.query.get_or_404(dataset_id)
        if dataset.user_id != current_user.id:
            return jsonify({'error': '无权访问'}), 403

        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], dataset.filename)
        ext = dataset.filename.rsplit('.', 1)[1].lower()

        if ext == 'csv':
            df = pd.read_csv(filepath)
        elif ext in ['xlsx', 'xls']:
            df = pd.read_excel(filepath)
        elif ext == 'json':
            df = pd.read_json(filepath)
        elif ext == 'parquet':
            df = pd.read_parquet(filepath)

        # 转换为JSON
        output = os.path.join(current_app.config['UPLOAD_FOLDER'], f'{dataset.name}.json')
        df.to_json(output, orient='records', force_ascii=False)

        return send_file(
            output,
            mimetype='application/json',
            as_attachment=True,
            download_name=f'{dataset.name}.json'
        )

    except Exception as e:
        return jsonify({'error': str(e)}), 500
