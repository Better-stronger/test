##用户的类


class User:
    def __init__(
        self, user_id, username, password_hash, email,
        phone=None, vip_expire_at=None, is_active=1,
        register_time=None, last_login_time=None, user_type="普通用户"
    ):
        self.user_id = user_id                # 用户ID（主键）
        self.username = username              # 用户名
        self.password_hash = password_hash    # 密码加密哈希
        self.email = email                    # 邮箱
        self.phone = phone                    # 手机
        self.vip_expire_at = vip_expire_at    # VIP 到期时间
        self.is_active = is_active            # 账号是否启用
        self.register_time = register_time    # 注册时间
        self.last_login_time = last_login_time# 最后登录时间
        self.user_type = user_type            # 普通用户/VIP/管理员

    # 转字典（接口返回用）
    def to_dict(self):
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "phone": self.phone,
            "vip_expire_at": self.vip_expire_at,
            "user_type": self.user_type
        }