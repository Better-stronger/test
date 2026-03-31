##聊天记录的类

class ChatRecord:
    def __init__(
        self, chat_id, user_id, user_msg, ai_reply,
        emotion_tag="平静", is_high_risk=0, chat_time=None
    ):
        self.chat_id = chat_id                # 对话ID
        self.user_id = user_id                # 用户ID
        self.user_msg = user_msg              # 用户消息
        self.ai_reply = ai_reply              # AI回复
        self.emotion_tag = emotion_tag        # 情绪标签
        self.is_high_risk = is_high_risk      # 是否高危
        self.chat_time = chat_time            # 对话时间

    def to_dict(self):
        return {
            "chat_id": self.chat_id,
            "user_id": self.user_id,
            "user_msg": self.user_msg,
            "ai_reply": self.ai_reply,
            "emotion_tag": self.emotion_tag,
            "is_high_risk": self.is_high_risk,
            "chat_time": self.chat_time
        }