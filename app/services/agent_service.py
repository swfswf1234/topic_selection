import uuid
from typing import Optional, Dict, Any
from sqlalchemy.orm import Session

from app.models.user import AgentSession
from app.schemas.agent import QuestionResponse, QuestionOption
from app.agents.prompts import MOTIVATION_QUESTIONS, KNOWLEDGE_QUESTIONS


class AgentService:
    STEPS = ["motivation", "knowledge", "direction", "recommend"]
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_session(self, user_id: str, initial_interest: str = "") -> AgentSession:
        session_id = str(uuid.uuid4())
        session = AgentSession(
            id=session_id,
            user_id=user_id,
            current_step="motivation",
            session_data={"initial_interest": initial_interest},
            user_answers=[],
            motivation_type=[],
            knowledge_level={}
        )
        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)
        return session
    
    async def get_session(self, session_id: str) -> Optional[AgentSession]:
        return self.db.query(AgentSession).filter(AgentSession.id == session_id).first()
    
    async def get_next_question(self, session_id: str) -> Optional[QuestionResponse]:
        session = await self.get_session(session_id)
        if not session:
            return None
        
        current_step = session.current_step
        
        if current_step == "motivation":
            return QuestionResponse(
                question_id="motivation_1",
                question_type="motivation",
                question_text="你希望通过研究实现什么？",
                options=[
                    QuestionOption(key="A", text="推动社会进步", description="如教育普世化、低资源语言处理"),
                    QuestionOption(key="B", text="学术成就", description="如底层创新、发表顶级期刊"),
                    QuestionOption(key="C", text="解决工业痛点", description="如零幻觉法律/医疗系统"),
                    QuestionOption(key="D", text="探索未知领域", description="如基础研究、长期研究"),
                ],
                multi_select=True
            )
        
        elif current_step == "knowledge":
            return QuestionResponse(
                question_id="knowledge_1",
                question_type="knowledge",
                question_text="以下关于机器学习的描述，哪些是正确的？",
                options=[
                    QuestionOption(key="A", text="梯度下降总是能找到全局最优解"),
                    QuestionOption(key="B", text="正则化可以防止过拟合"),
                    QuestionOption(key="C", text="神经网络层数越多效果一定越好"),
                ],
                multi_select=False
            )
        
        return None
    
    async def process_answer(self, session_id: str, answer) -> Dict[str, Any]:
        session = await self.get_session(session_id)
        if not session:
            return {"status": "error", "message": "Session not found"}
        
        current_answers = session.user_answers or []
        current_answers.append({"step": session.current_step, "answer": answer.dict()})
        session.user_answers = current_answers
        
        if session.current_step == "motivation":
            session.motivation_type = answer.options
            session.current_step = "knowledge"
        elif session.current_step == "knowledge":
            session.knowledge_level = {"assessment": answer.answer}
            session.current_step = "direction"
        elif session.current_step == "direction":
            session.current_step = "recommend"
        
        self.db.commit()
        
        next_question = await self.get_next_question(session_id)
        
        return {
            "status": "success",
            "next_question": next_question,
            "current_step": session.current_step
        }
    
    async def generate_recommendations(self, session_id: str) -> list:
        return []
