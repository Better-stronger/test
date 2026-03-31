##高风险词的类


class RiskWord:
    def __init__(
        self, word_id, word, risk_level, category,
        action="warning", is_active=1, created_by=None
    ):
        self.word_id = word_id
        self.word = word
        self.risk_level = risk_level  # 1-10
        self.category = category      # 抑郁/自伤/暴力
        self.action = action          # warning / block
        self.is_active = is_active
        self.created_by = created_by  # 管理员ID

    def to_dict(self):
        return {
            "word_id": self.word_id,
            "word": self.word,
            "risk_level": self.risk_level,
            "category": self.category,
            "action": self.action,
            "is_active": self.is_active
        }