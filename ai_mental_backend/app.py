from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # 解决跨域

# 首页测试接口
@app.route('/')
def index():
    return {
        "code": 200,
        "msg": "心屿AI后端运行成功（无数据库版本）",
        "status": "ok"
    }



# ----------------------
# 路由已规划，暂不启用
# ----------------------
# from routes.auth import bp
# app.register_blueprint(bp, url_prefix='/auth')

# from routes.chat import bp
# app.register_blueprint(bp, url_prefix='/chat')

# from routes.diary import bp
# app.register_blueprint(bp, url_prefix='/diary')

# from routes.test import bp
# app.register_blueprint(bp, url_prefix='/test')

# from routes.resource import bp
# app.register_blueprint(bp, url_prefix='/resource')

# from routes.admin import bp
# app.register_blueprint(bp, url_prefix='/admin')

# from routes.vip import bp
# app.register_blueprint(bp, url_prefix='/vip')

# from routes.risk import bp
# app.register_blueprint(bp, url_prefix='/risk')


# ------------------------------
# 下面可以写暂时不需要数据库的接口
# ------------------------------






# 登录接口（假数据）
@app.route('/auth/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    # 暂时不查库，直接返回成功
    return jsonify({
        "code": 200,
        "msg": "登录成功",
        "data": {
            "token": "fake-token-123456",
            "user_id": 1,
            "is_vip": False
        }
    })

# AI对话接口（假回复）
@app.route('/chat/send', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message')

    return jsonify({
        "code": 200,
        "data": {
            "reply": "我是心屿AI，我在听你说～（测试回复）",
            "emotion": "平静",
            "is_risk": False
        }
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)