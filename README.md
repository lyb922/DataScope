# DataScope 📊

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/Flask-3.0-green.svg" alt="Flask">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License">
  <img src="https://img.shields.io/badge/PRs-Welcome-brightgreen.svg" alt="PRs Welcome">
</p>

<p align="center">
  <strong>强大的数据分析与可视化平台，让数据说话</strong>
</p>

<p align="center">
  <a href="#功能特性">功能特性</a> •
  <a href="#快速开始">快速开始</a> •
  <a href="#截图展示">截图展示</a> •
  <a href="#技术架构">技术架构</a> •
  <a href="#贡献指南">贡献指南</a>
</p>

---

## 📸 截图展示

<!-- 请在此处添加项目截图 -->
<!-- ![首页](screenshots/home.png) -->
<!-- ![仪表盘](screenshots/dashboard.png) -->
<!-- ![数据分析](screenshots/analysis.png) -->
<!-- ![可视化](screenshots/visualization.png) -->

> 💡 **提示**：运行项目后，访问 http://localhost:5000 即可看到完整界面

---

## ✨ 功能特性

### 数据管理
- 📁 **多格式支持**：CSV、Excel、JSON、Parquet
- 🔍 **数据预览**：快速查看数据集基本信息
- 📊 **统计摘要**：自动生成数据统计信息

### 数据分析
- 📈 **探索性分析 (EDA)**：一键生成统计报告
- 📉 **分布分析**：查看各列数据分布情况
- 🔗 **相关性分析**：计算数值列之间的相关性

### 数据可视化
- 📊 **折线图**：展示数据趋势
- 📊 **柱状图**：对比数据大小
- 📊 **散点图**：分析变量关系
- 📊 **饼图**：展示数据占比
- 🎨 **ECharts**：专业级图表渲染

### 数据导出
- 📥 **CSV 导出**：通用数据格式
- 📥 **Excel 导出**：办公软件兼容
- 📥 **JSON 导出**：Web 开发友好

### 用户系统
- 👤 **用户注册/登录**：安全的账户系统
- 🔒 **数据隔离**：每个用户独立的数据空间
- 📝 **操作记录**：完整的分析历史

---

## 🚀 快速开始

### 方式一：一键启动（推荐）

```bash
# Windows 用户双击运行
start.bat
```

### 方式二：手动安装

```bash
# 1. 克隆项目
git clone https://github.com/lyb922/DataScope.git
cd DataScope

# 2. 创建虚拟环境（推荐）
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# 3. 安装依赖
pip install -r requirements.txt

# 4. 生成示例数据
python generate_sample_data.py

# 5. 启动应用
python app.py
```

### 方式三：Docker 部署

```bash
# 构建镜像
docker build -t datascpe .

# 运行容器
docker run -p 5000:5000 datascpe
```

---

## 📁 项目结构

```
DataScope/
├── app.py                  # 主程序入口
├── config.py               # 配置文件
├── requirements.txt        # 依赖列表
├── start.bat               # 一键启动脚本
├── generate_sample_data.py # 示例数据生成
├── .gitignore              # Git 忽略文件
│
├── models/                 # 数据模型
│   └── __init__.py
│
├── routes/                 # 路由控制器
│   ├── __init__.py
│   ├── main_routes.py      # 主页路由
│   ├── auth_routes.py      # 认证路由
│   ├── data_routes.py      # 数据管理路由
│   ├── analysis_routes.py  # 分析路由
│   ├── visualization_routes.py  # 可视化路由
│   └── export_routes.py    # 导出路由
│
├── templates/              # 页面模板
│   ├── base.html           # 基础模板
│   ├── index.html          # 首页
│   ├── login.html          # 登录页
│   ├── register.html       # 注册页
│   ├── dashboard.html      # 仪表盘
│   ├── data/               # 数据管理页面
│   ├── analysis/           # 分析页面
│   └── visualization/      # 可视化页面
│
├── static/                 # 静态资源
│   ├── css/                # 样式文件
│   ├── js/                 # JavaScript 文件
│   └── uploads/            # 上传文件目录
│
└── data/                   # 示例数据目录
    ├── 学生成绩数据.csv
    ├── 电商销售数据.csv
    └── 天气监测数据.csv
```

---

## 🛠️ 技术架构

### 后端
- **Flask** - Web 框架
- **SQLAlchemy** - ORM 数据库
- **Pandas** - 数据处理
- **NumPy** - 数值计算
- **Scikit-learn** - 机器学习

### 前端
- **Bootstrap 5** - UI 框架
- **ECharts** - 图表库
- **JavaScript** - 交互逻辑

### 数据库
- **SQLite** - 开发环境
- **PostgreSQL** - 生产环境（可选）

---

## 📊 示例数据

项目内置 3 个示例数据集：

| 数据集 | 记录数 | 描述 |
|--------|--------|------|
| 学生成绩数据.csv | 500 | 学生各科成绩、GPA 等 |
| 电商销售数据.csv | 1000 | 订单、产品、销售额等 |
| 天气监测数据.csv | 365 | 温度、湿度、气压等 |

运行以下命令生成示例数据：

```bash
python generate_sample_data.py
```

---

## 🔧 配置说明

编辑 `config.py` 文件进行配置：

```python
class Config:
    SECRET_KEY = 'your-secret-key'  # 密钥
    SQLALCHEMY_DATABASE_URI = 'sqlite:///datascpe.db'  # 数据库
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 上传限制 50MB
    PER_PAGE = 20  # 每页显示条数
```

---

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交改动 (`git commit -m 'Add some AmazingFeature'`)
4. 推送分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

---

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

---

## 🙏 致谢

- [Flask](https://flask.palletsprojects.com/) - Web 框架
- [Pandas](https://pandas.pydata.org/) - 数据处理
- [ECharts](https://echarts.apache.org/) - 可视化图表
- [Bootstrap](https://getbootstrap.com/) - 前端框架

---

<div align="center">

**如果这个项目对你有帮助，请给一个 ⭐ Star 支持一下！**

</div>
