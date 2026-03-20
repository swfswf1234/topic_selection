from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.schemas.agent import (
    AgentSessionCreate,
    AgentSessionResponse,
    AgentAnswerRequest,
    AgentResponse
)
from app.services.agent_service import AgentService

router = APIRouter(prefix="/agent", tags=["选题Agent"])


@router.post("/session", response_model=AgentSessionResponse)
async def create_session(
    user_id: str,
    initial_interest: str = "",
    db: Session = Depends(get_db)
):
    agent_service = AgentService(db)
    session = await agent_service.create_session(user_id, initial_interest)
    return session


@router.get("/session/{session_id}")
async def get_session(
    session_id: str,
    db: Session = Depends(get_db)
):
    agent_service = AgentService(db)
    session = await agent_service.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session


@router.post("/session/{session_id}/question")
async def get_next_question(
    session_id: str,
    db: Session = Depends(get_db)
):
    agent_service = AgentService(db)
    question = await agent_service.get_next_question(session_id)
    return {"question": question}


@router.post("/session/{session_id}/answer", response_model=AgentResponse)
async def submit_answer(
    session_id: str,
    answer: AgentAnswerRequest,
    db: Session = Depends(get_db)
):
    agent_service = AgentService(db)
    result = await agent_service.process_answer(session_id, answer)
    return result


@router.post("/session/{session_id}/recommend")
async def get_recommendations(
    session_id: str,
    db: Session = Depends(get_db)
):
    agent_service = AgentService(db)
    recommendations = await agent_service.generate_recommendations(session_id)
    return {"recommendations": recommendations}
