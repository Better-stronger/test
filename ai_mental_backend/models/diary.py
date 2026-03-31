##情绪日记的类

class EmotionDiary:
    def __init__(self, entry_id, user_id, emotion_tag, content, created_at):
        self.entry_id = entry_id
        self.user_id = user_id
        self.emotion_tag = emotion_tag  # 情绪：焦虑/开心/低落
        self.content = content
        self.created_at = created_at

    def to_dict(self):
        return {
            "entry_id": self.entry_id,
            "user_id": self.user_id,
            "emotion_tag": self.emotion_tag,
            "content": self.content,
            "created_at": self.created_at
        }