#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
数据分析路由
"""

import json
import pandas as pd
import numpy as np
from flask import render_template, request, jsonify, current_app
from flask_login import login_required, current_user
from . import analysis
from models import db, Dataset, Analysis

def load_dataset(dataset_id):
    """加载数据集"""
    dataset = Dataset.query.get_or_404(dataset_id)
    if dataset.user_id != current_user.id:
        return None, None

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

    return dataset, df

@analysis.route('/<int:dataset_id>')
@login_required
def index(dataset_id):
    """分析页面"""
    dataset = Dataset.query.get_or_404(dataset_id)
    if dataset.user_id != current_user.id:
        return jsonify({'error': '无权访问'}), 403

    return render_template('analysis/index.html', dataset=dataset)

@analysis.route('/eda/<int:dataset_id>', methods=['POST'])
@login_required
def eda(dataset_id):
    """探索性数据分析"""
    try:
        dataset, df = load_dataset(dataset_id)
        if df is None:
            return jsonify({'error': '数据集不存在'}), 404

        # 基本统计
        stats = {
            'rows': len(df),
            'columns': len(df.columns),
            'missing': df.isnull().sum().to_dict(),
            'dtypes': df.dtypes.astype(str).to_dict(),
            'numeric_stats': {},
            'categorical_stats': {}
        }

        # 数值列统计
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        for col in numeric_cols:
            stats['numeric_stats'][col] = {
                'mean': float(df[col].mean()) if not df[col].isna().all() else None,
                'std': float(df[col].std()) if not df[col].isna().all() else None,
                'min': float(df[col].min()) if not df[col].isna().all() else None,
                'max': float(df[col].max()) if not df[col].isna().all() else None,
                'median': float(df[col].median()) if not df[col].isna().all() else None
            }

        # 分类列统计
        categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
        for col in categorical_cols[:10]:  # 只取前10列
            stats['categorical_stats'][col] = {
                'unique': int(df[col].nunique()),
                'top': df[col].mode().iloc[0] if len(df[col].mode()) > 0 else None,
                'freq': int(df[col].value_counts().iloc[0]) if len(df[col].value_counts()) > 0 else 0
            }

        # 相关性矩阵
        if len(numeric_cols) > 1:
            corr = df[numeric_cols].corr()
            stats['correlation'] = corr.to_dict()

        # 保存分析记录
        analysis_record = Analysis(
            name=f'EDA分析 - {dataset.name}',
            analysis_type='eda',
            parameters=json.dumps({'dataset_id': dataset_id}),
            result=json.dumps(stats, default=str),
            dataset_id=dataset_id
        )
        db.session.add(analysis_record)
        db.session.commit()

        return jsonify(stats)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis.route('/distribution/<int:dataset_id>', methods=['POST'])
@login_required
def distribution(dataset_id):
    """分布分析"""
    try:
        dataset, df = load_dataset(dataset_id)
        if df is None:
            return jsonify({'error': '数据集不存在'}), 404

        column = request.json.get('column')
        if column not in df.columns:
            return jsonify({'error': '列不存在'}), 400

        col_data = df[column].dropna()

        if pd.api.types.is_numeric_dtype(col_data):
            # 数值列：直方图数据
            hist, bin_edges = np.histogram(col_data, bins=20)
            result = {
                'type': 'numeric',
                'column': column,
                'histogram': {
                    'counts': hist.tolist(),
                    'bins': bin_edges.tolist()
                },
                'stats': {
                    'mean': float(col_data.mean()),
                    'std': float(col_data.std()),
                    'min': float(col_data.min()),
                    'max': float(col_data.max())
                }
            }
        else:
            # 分类列：柱状图数据
            value_counts = col_data.value_counts().head(20)
            result = {
                'type': 'categorical',
                'column': column,
                'bar': {
                    'labels': value_counts.index.tolist(),
                    'values': value_counts.values.tolist()
                }
            }

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis.route('/correlation/<int:dataset_id>', methods=['POST'])
@login_required
def correlation(dataset_id):
    """相关性分析"""
    try:
        dataset, df = load_dataset(dataset_id)
        if df is None:
            return jsonify({'error': '数据集不存在'}), 404

        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

        if len(numeric_cols) < 2:
            return jsonify({'error': '至少需要2个数值列'}), 400

        # 计算相关性矩阵
        corr = df[numeric_cols].corr()

        # 转换为热力图数据格式
        result = {
            'columns': numeric_cols,
            'matrix': corr.values.tolist()
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500
