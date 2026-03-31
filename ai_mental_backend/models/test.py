##心理测试与测试结果的类

# 心理测试量表（题库）
class PsychologicalTest:
    def __init__(self, test_id, title, description, questions, scoring_rule):
        self.test_id = test_id
        self.title = title
        self.description = description
        self.questions = questions  # JSON 题目列表
        self.scoring_rule = scoring_rule  # JSON 评分规则

    def to_dict(self):
        return {
            "test_id": self.test_id,
            "title": self.title,
            "description": self.description,
            "questions": self.questions,
            "scoring_rule": self.scoring_rule
        }

# 测试结果
class TestResult:
    def __init__(self, result_id, user_id, test_id, score, interpretation, taken_at):
        self.result_id = result_id
        self.user_id = user_id
        self.test_id = test_id
        self.score = score
        self.interpretation = interpretation  # 报告
        self.taken_at = taken_at

    def to_dict(self):
        return {
            "result_id": self.result_id,
            "user_id": self.user_id,
            "test_id": self.test_id,
            "score": self.score,
            "interpretation": self.interpretation,
            "taken_at": self.taken_at
        }