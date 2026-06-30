#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
数据管理路由
"""

import os
import uuid
import pandas as pd
from flask import render_template, request, redirect, url_for, flash, jsonify, current_app, session
from werkzeug.utils import secure_filename
from . import data
from models import db, Dataset

ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls', 'json', 'parquet'}

def allowed_file(filename):
    """检查文件格式是否允许"""
    if '.' not in filename:
        return False
    ext = filename.rsplit('.', 1)[1].lower()
    return ext in ALLOWED_EXTENSIONS

def get_file_extension(filename):
    """安全获取文件扩展名"""
    if '.' not in filename:
        return None
    return filename.rsplit('.', 1)[1].lower()

def get_user_id():
    """获取当前用户ID"""
    return session.get('user_id')

@data.route('/')
def index():
    """数据集列表"""
    user_id = get_user_id()
    datasets = Dataset.query.filter_by(user_id=user_id).order_by(Dataset.upload_time.desc()).all()
    return render_template('data/index.html', datasets=datasets)

@data.route('/upload', methods=['GET', 'POST'])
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
            # 获取原始文件扩展名
            original_filename = file.filename
            ext = get_file_extension(original_filename)

            # 安全处理文件名
            safe_filename = secure_filename(original_filename)
            if not safe_filename or '.' not in safe_filename:
                # 如果 secure_filename 移除了扩展名，手动添加
                safe_filename = f'dataset_{uuid.uuid4().hex[:8]}.{ext}'

            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], safe_filename)
            file.save(filepath)

            # 读取数据获取基本信息
            try:
                if ext == 'csv':
                    df = pd.read_csv(filepath, nrows=1000)
                elif ext in ['xlsx', 'xls']:
                    df = pd.read_excel(filepath, nrows=1000)
                elif ext == 'json':
                    df = pd.read_json(filepath, nrows=1000)
                elif ext == 'parquet':
                    df = pd.read_parquet(filepath)
                else:
                    raise ValueError(f'不支持的文件格式: {ext}')

                # 获取完整行数
                if ext == 'csv':
                    total_rows = sum(1 for _ in open(filepath)) - 1
                else:
                    total_rows = len(df)

                # 保存数据集信息
                dataset = Dataset(
                    name=request.form.get('name', original_filename),
                    filename=safe_filename,
                    rows=total_rows,
                    columns=len(df.columns),
                    file_size=os.path.getsize(filepath),
                    user_id=get_user_id()
                )
                db.session.add(dataset)
                db.session.commit()

                flash('数据集上传成功！', 'success')
                return redirect(url_for('data.view', id=dataset.id))

            except Exception as e:
                if os.path.exists(filepath):
                    os.remove(filepath)
                flash(f'文件读取失败: {str(e)}', 'error')
                return redirect(request.url)
        else:
            flash('不支持的文件格式，请上传 CSV、Excel、JSON 或 Parquet 文件', 'error')

    return render_template('data/upload.html')

@data.route('/view/<int:id>')
def view(id):
    """查看数据集详情"""
    dataset = Dataset.query.get_or_404(id)
    if dataset.user_id != get_user_id():
        flash('无权访问此数据集', 'error')
        return redirect(url_for('data.index'))

    # 读取数据预览
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], dataset.filename)
    try:
        ext = get_file_extension(dataset.filename)
        if ext == 'csv':
            df = pd.read_csv(filepath, nrows=100)
        elif ext in ['xlsx', 'xls']:
            df = pd.read_excel(filepath, nrows=100)
        elif ext == 'json':
            df = pd.read_json(filepath, nrows=100)
        elif ext == 'parquet':
            df = pd.read_parquet(filepath)
        else:
            raise ValueError(f'不支持的文件格式: {ext}')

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
def delete(id):
    """删除数据集"""
    dataset = Dataset.query.get_or_404(id)
    if dataset.user_id != get_user_id():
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
