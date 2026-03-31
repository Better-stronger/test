# -*- coding: utf-8 -*-
# 统一导出所有模型，方便app.py导入
from .admin import Admin
from .chat import ChatRecord
from .collection import Collection
from .diary import EmotionDiary
from .resource import PsychologicalResource
from .risk_word import RiskWord
from .test import PsychologicalTest, TestResult
from .user import User
from .vip_order import VipOrder