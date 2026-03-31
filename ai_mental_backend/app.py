# 心屿AI情绪陪伴平台 - 后端入口文件
from flask import Flask, jsonify, request

# 初始化 Flask 应用
app = Flask(__name__)

# ===================== 测试接口（启动成功就能访问） =====================
@app.route('/')
def index():
    return "✅ 后端启动成功！心屿AI情绪陪伴平台运行中～"

# ===================== 导入你写好的所有数据模型 =====================
# 这些就是你们要求的【数据模型类】
from models.user import User
from models.chat import ChatRecord
from models.test import TestResult, PsychologicalTest
from models.diary import EmotionDiary
from models.resource import PsychologicalResource
from models.admin import Admin
from models.vip_order import VipOrder
from models.risk_word import RiskWord
from models.collection import Collection

# ===================== 登录接口示例（基于模型） =====================
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    # 使用 User 数据模型创建对象
    user = User(
        user_id="10001",
        username=username,
        password_hash=password,
        email="test@ai.com"
    )

    return jsonify({
        "code": 200,
        "msg": "登录成功",
        "data": user.to_dict()
    })

# ===================== 聊天接口示例（基于模型） =====================
@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_id = data.get('user_id')
    content = data.get('content')

    # 使用 ChatRecord 数据模型
    record = ChatRecord(
        chat_id="1",
        user_id=user_id,
        user_msg=content,
        ai_reply="我是AI，我在听你说话～",
        emotion_tag="平静"
    )

    return jsonify({
        "code": 200,
        "msg": "对话成功",
        "data": record.to_dict()
    })

# ===================== 启动服务 =====================
if __name__ == '__main__':
    app.run(debug=True, port=5000)