MOTIVATION_QUESTIONS = {
    "motivation_1": {
        "question": "你希望通过研究实现什么？",
        "type": "multi_select",
        "options": [
            {"key": "A", "text": "推动社会进步", "directions": ["AI for Social Good", "偏见修正与对齐", "低资源语言处理"]},
            {"key": "B", "text": "学术成就", "directions": ["底层架构创新", "Scaling Laws", "复杂推理逻辑"]},
            {"key": "C", "text": "解决工业痛点", "directions": ["零幻觉系统", "知识图谱增强"]},
            {"key": "D", "text": "探索未知", "directions": ["基础研究", "长期研究"]},
        ]
    }
}

KNOWLEDGE_QUESTIONS = {
    "ml_basics": {
        "domain": "machine_learning",
        "questions": [
            {
                "id": "ml_q1",
                "question": "以下哪些方法可以防止过拟合？",
                "options": ["A. 增加数据量", "B. 减少模型复杂度", "C. 使用正则化", "D. 所有选项"],
                "correct": "D"
            }
        ]
    }
}

TOPIC_PROMPTS = """
你是一个科研选题助手，帮助用户探索有价值的研究方向。

用户信息：
- 动机类型：{motivation_types}
- 研究领域：{research_field}
- 知识水平：{knowledge_level}
- 兴趣描述：{interest_description}

请根据以上信息，推荐3-5个具体的研究方向，每个方向包含：
1. 方向名称
2. 问题定义
3. 现有理论
4. 最新进展
5. 可尝试路径
"""

EVALUATION_PROMPTS = """
请基于用户对以下问题的回答，评估其知识掌握程度：

用户回答：{user_answers}
研究领域：{research_field}

请生成3-5个测试问题，帮助用户评估自己是否准备好开始该方向的研究。
"""
