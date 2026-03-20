"""
科研选题助手 - FastAPI 项目结构
"""

topic_selection/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI 入口
│   ├── config.py                  # 配置管理
│   │
│   ├── api/                       # API 路由层
│   │   ├── __init__.py
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── router.py          # 路由汇总
│   │   │   ├── user.py            # 用户相关接口
│   │   │   ├── topic.py           # 选题相关接口
│   │   │   ├── agent.py           # Agent 交互接口
│   │   │   └── guide.py           # 用户指南接口(RAG)
│   │
│   ├── core/                      # 核心模块
│   │   ├── __init__.py
│   │   ├── security.py            # 安全认证
│   │   ├── dependencies.py        # 依赖注入
│   │   └── exceptions.py          # 自定义异常
│   │
│   ├── schemas/                   # Pydantic 模型
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── topic.py
│   │   ├── agent.py
│   │   └── common.py
│   │
│   ├── models/                    # 数据库模型
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── topic.py
│   │   └── knowledge.py
│   │
│   ├── services/                  # 业务逻辑层
│   │   ├── __init__.py
│   │   ├── user_service.py
│   │   ├── topic_service.py
│   │   ├── agent_service.py       # 选题Agent核心逻辑
│   │   ├── recommendation.py      # 推荐引擎
│   │   ├── knowledge_graph.py     # 知识图谱
│   │   └── rag_service.py         # RAG问答服务
│   │
│   ├── agents/                    # Agent 模块
│   │   ├── __init__.py
│   │   ├── base.py                # Agent 基类
│   │   ├── topic_agent.py         # 选题Agent
│   │   ├── evaluator.py           # 评估引擎
│   │   └── prompts.py             # Prompt 模板
│   │
│   ├── retrieval/                 # 检索模块
│   │   ├── __init__.py
│   │   ├── vector_store.py        # 向量存储
│   │   ├── paper_retriever.py     # 论文召回
│   │   └── knowledge_retriever.py # 知识召回
│   │
│   └── db/                        # 数据库
│       ├── __init__.py
│       ├── database.py           # 数据库连接
│       ├── redis.py              # Redis 缓存
│       └── neo4j.py               # 图数据库
│
├── agents/                        # Agent 独立服务(可选)
│   ├── __init__.py
│   ├── topic_selector/
│   │   ├── __init__.py
│   │   ├── motivation_evaluator.py
│   │   ├── knowledge_assessor.py
│   │   └── direction_explorer.py
│   └── train/
│
├── ml/                            # 机器学习模块
│   ├── __init__.py
│   ├── embedding.py              # 向量化
│   ├── ranker.py                 # 排序模型
│   └── user_profile.py           # 用户画像
│
├── scripts/                       # 脚本
│   ├── init_db.py
│   ├── build_knowledge_graph.py
│   └── import_papers.py
│
├── tests/                         # 测试
│   ├── __init__.py
│   ├── api/
│   ├── services/
│   └── agents/
│
├── app.log                        # 日志
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
