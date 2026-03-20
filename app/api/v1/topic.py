from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

router = APIRouter(prefix="/topics", tags=["选题管理"])


@router.get("/")
async def list_topics():
    return {"topics": []}


@router.get("/{topic_id}")
async def get_topic(topic_id: str):
    return {"id": topic_id}
