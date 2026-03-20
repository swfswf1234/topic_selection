from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from datetime import datetime


class AgentSessionCreate(BaseModel):
    user_id: str
    initial_interest: str = ""


class AgentSessionResponse(BaseModel):
    session_id: str
    user_id: str
    current_step: str
    created_at: datetime


class AgentAnswerRequest(BaseModel):
    answer: str
    options: Optional[List[str]] = None


class QuestionOption(BaseModel):
    key: str
    text: str
    description: Optional[str] = None


class QuestionResponse(BaseModel):
    question_id: str
    question_type: str
    question_text: str
    options: List[QuestionOption]
    multi_select: bool = False


class DirectionInfo(BaseModel):
    name: str
    problem_definition: str
    existing_theory: str
    latest_progress: str
    attempt_path: str
    relevance_score: float


class EvaluationQuestions(BaseModel):
    questions: List[dict]


class AgentResponse(BaseModel):
    status: str
    next_question: Optional[QuestionResponse] = None
    evaluation_result: Optional[EvaluationQuestions] = None
    directions: Optional[List[DirectionInfo]] = None
    message: Optional[str] = None
