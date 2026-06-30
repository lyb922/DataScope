#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
数据管理路由
"""

import os
import pandas as pd
from flask import render_template, request, redirect, url_for, flash, jsonify, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from . import data
from models import db, Dataset

ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls', 'json', 'parquet'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@data.route('/')
@login_required
def index():
    """数据集列表"""
    datasets = Dataset.query.filter_by(user_id=current_user.id).order_by(Dataset.upload_time.desc()).all()
    return render_template('data/index.html', datasets=datasets)

@data.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    """上传数据集"""
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('没有选择文件', 'error')
            return redirect(request.url)

        file = request.files['file']
        if file.filename == '':
            flash('没有选择文件', 'error')
            return redirect(request.url)

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            # 读取数据获取基本信息
            try:
                ext = filename.rsplit('.', 1)[1].lower()
                if ext == 'csv':
                    df = pd.read_csv(filepath, nrows=1000)
                elif ext in ['xlsx', 'xls']:
                    df = pd.read_excel(filepath, nrows=1000)
                elif ext == 'json':
                    df = pd.read_json(filepath, nrows=1000)
                elif ext == 'parquet':
                    df = pd.read_parquet(filepath)

                # 获取完整行数
                if ext == 'csv':
                    total_rows = sum(1 for _ in open(filepath)) - 1
                else:
                    total_rows = len(df)

                # 保存数据集信息
                dataset = Dataset(
                    name=request.form.get('name', filename),
                    filename=filename,
                    rows=total_rows,
                    columns=len(df.columns),
                    file_size=os.path.getsize(filepath),
                    user_id=current_user.id
                )
                db.session.add(dataset)
                db.session.commit()

                flash('数据集上传成功！', 'success')
                return redirect(url_for('data.view', id=dataset.id))

            except Exception as e:
                os.remove(filepath)
                flash(f'文件读取失败: {str(e)}', 'error')
                return redirect(request.url)
        else:
            flash('不支持的文件格式，请上传 CSV、Excel、JSON 或 Parquet 文件', 'error')

    return render_template('data/upload.html')

@data.route('/view/<int:id>')
@login_required
def view(id):
    """查看数据集详情"""
    dataset = Dataset.query.get_or_404(id)
    if dataset.user_id != current_user.id:
        flash('无权访问此数据集', 'error')
        return redirect(url_for('data.index'))

    # 读取数据预览
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], dataset.filename)
    try:
        ext = dataset.filename.rsplit('.', 1)[1].lower()
        if ext == 'csv':
            df = pd.read_csv(filepath, nrows=100)
        elif ext in ['xlsx', 'xls']:
            df = pd.read_excel(filepath, nrows=100)
        elif ext == 'json':
            df = pd.read_json(filepath, nrows=100)
        elif ext == 'parquet':
            df = pd.read_parquet(filepath)

        preview = df.head(20).to_html(classes='table table-striped', index=False)
        columns = df.columns.tolist()
        dtypes = df.dtypes.to_dict()
        stats = df.describe().to_html(classes='table table-striped')
    except Exception as e:
        preview = f'<p class="text-danger">数据读取失败: {str(e)}</p>'
        columns = []
        dtypes = {}
        stats = ''

    return render_template('data/view.html', dataset=dataset, preview=preview,
                         columns=columns, dtypes=dtypes, stats=stats)

@data.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    """删除数据集"""
    dataset = Dataset.query.get_or_404(id)
    if dataset.user_id != current_user.id:
        flash('无权删除此数据集', 'error')
        return redirect(url_for('data.index'))

    # 删除文件
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], dataset.filename)
    if os.path.exists(filepath):
        os.remove(filepath)

    # 删除数据库记录
    db.session.delete(dataset)
    db.session.commit()

    flash('数据集已删除', 'success')
    return redirect(url_for('data.index'))
