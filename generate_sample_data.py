#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
生成示例数据集
"""

import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def create_data_dir():
    """创建数据目录"""
    os.makedirs('data', exist_ok=True)

def generate_student_scores():
    """生成学生成绩数据"""
    np.random.seed(42)
    n = 500

    data = {
        '学号': [f'STU{i:04d}' for i in range(1, n+1)],
        '姓名': [f'学生{i}' for i in range(1, n+1)],
        '性别': np.random.choice(['男', '女'], n),
        '年龄': np.random.randint(18, 25, n),
        '专业': np.random.choice(['计算机科学', '数据科学', '人工智能', '软件工程', '信息安全'], n),
        '语文': np.random.normal(75, 10, n).clip(50, 100).astype(int),
        '数学': np.random.normal(70, 15, n).clip(40, 100).astype(int),
        '英语': np.random.normal(72, 12, n).clip(45, 100).astype(int),
        '物理': np.random.normal(68, 14, n).clip(35, 100).astype(int),
        '化学': np.random.normal(65, 13, n).clip(30, 100).astype(int),
    }

    df = pd.DataFrame(data)
    df['GPA'] = ((df['语文'] + df['数学'] + df['英语'] + df['物理'] + df['化学']) / 5 / 20).round(2)
    df['总分'] = df['语文'] + df['数学'] + df['英语'] + df['物理'] + df['化学']

    df.to_csv('data/学生成绩数据.csv', index=False, encoding='utf-8-sig')
    print(f"[OK] 学生成绩数据.csv 已生成 ({len(df)} 条记录)")

def generate_ecommerce_data():
    """生成电商销售数据"""
    np.random.seed(42)
    n = 1000

    products = ['手机', '笔记本电脑', '平板电脑', '耳机', '智能手表', '相机', '音箱', '键盘', '鼠标', '显示器']
    categories = ['电子产品', '电脑配件', '智能设备', '影音设备']
    cities = ['北京', '上海', '广州', '深圳', '杭州', '成都', '武汉', '南京', '重庆', '西安']

    data = {
        '订单号': [f'ORD{i:06d}' for i in range(1, n+1)],
        '产品': np.random.choice(products, n),
        '类别': np.random.choice(categories, n),
        '价格': np.random.uniform(100, 10000, n).round(2),
        '数量': np.random.randint(1, 5, n),
        '城市': np.random.choice(cities, n),
        '支付方式': np.random.choice(['支付宝', '微信', '银行卡', '信用卡'], n),
        '订单日期': [(datetime(2024, 1, 1) + timedelta(days=np.random.randint(0, 365))).strftime('%Y-%m-%d') for _ in range(n)],
    }

    df = pd.DataFrame(data)
    df['总金额'] = (df['价格'] * df['数量']).round(2)
    df['利润'] = (df['总金额'] * np.random.uniform(0.1, 0.3, n)).round(2)

    df.to_csv('data/电商销售数据.csv', index=False, encoding='utf-8-sig')
    print(f"[OK] 电商销售数据.csv 已生成 ({len(df)} 条记录)")

def generate_weather_data():
    """生成天气监测数据"""
    np.random.seed(42)
    n = 365

    dates = [datetime(2024, 1, 1) + timedelta(days=i) for i in range(n)]

    data = {
        '日期': [d.strftime('%Y-%m-%d') for d in dates],
        '月份': [d.month for d in dates],
        '城市': np.random.choice(['北京', '上海', '广州', '成都'], n),
        '最高温度': np.random.normal(20, 10, n).clip(-10, 40).round(1),
        '最低温度': np.random.normal(10, 10, n).clip(-20, 30).round(1),
        '湿度': np.random.normal(60, 15, n).clip(20, 100).round(1),
        '气压': np.random.normal(1013, 10, n).clip(990, 1040).round(1),
        '风速': np.random.exponential(5, n).clip(0, 30).round(1),
        '降水量': np.random.exponential(5, n).clip(0, 100).round(1),
    }

    df = pd.DataFrame(data)
    df['平均温度'] = ((df['最高温度'] + df['最低温度']) / 2).round(1)
    df['天气'] = np.where(df['降水量'] > 10, '雨',
                   np.where(df['降水量'] > 0, '小雨',
                   np.where(df['湿度'] > 80, '阴',
                   np.where(df['最高温度'] > 30, '晴热', '晴'))))

    df.to_csv('data/天气监测数据.csv', index=False, encoding='utf-8-sig')
    print(f"[OK] 天气监测数据.csv 已生成 ({len(df)} 条记录)")

if __name__ == '__main__':
    print("正在生成示例数据...\n")
    create_data_dir()
    generate_student_scores()
    generate_ecommerce_data()
    generate_weather_data()
    print("\n所有示例数据生成完成！")
    print("\n请将 data 目录下的 CSV 文件上传到 DataScope 平台进行分析")
