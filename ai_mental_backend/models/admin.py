##管理员的类


class Admin:
    def __init__(self, admin_id, username, password_hash, role, last_login=None):
        self.admin_id = admin_id
        self.username = username
        self.password_hash = password_hash
        self.role = role  # superadmin / admin
        self.last_login = last_login

    def to_dict(self):
        return {
            "admin_id": self.admin_id,
            "username": self.username,
            "role": self.role,
            "last_login": self.last_login
        }