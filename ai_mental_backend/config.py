#作为后续参考
#
#


# -*- coding: utf-8 -*-

import os
from datetime import timedelta

# 基础路径
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# -------------------------- MySQL数据库配置（完全适配你现有模型） --------------------------
# 请替换为你自己的MySQL账号密码
DB_USER = "root"
DB_PWD = "123456"
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "ai_mental_db"  # 请提前在MySQL中创建该数据库

# 数据库连接URI
SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DB_USER}:{DB_PWD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"
SQLALCHEMY_TRACK_MODIFICATIONS = False  # 关闭追踪，提升性能
SQLALCHEMY_ECHO = False  # 开发时可设为True，打印SQL语句，方便调试

# -------------------------- JWT认证配置（适配你现有用户/管理员模型） --------------------------
JWT_SECRET_KEY = "ai-mental-backend-2026-group-secret-key"  # 请替换为自己的随机密钥
JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=7)  # Token有效期7天

# -------------------------- 项目运行配置 --------------------------
DEBUG = True  # 开发环境设为True，上线设为False
PORT = 5000   # 后端运行端口
HOST = "0.0.0.0"  # 允许局域网访问