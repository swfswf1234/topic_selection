from fastapi import APIRouter
from app.api.v1 import agent, topic, user, guide

api_router = APIRouter()

api_router.include_router(agent.router)
api_router.include_router(topic.router)
api_router.include_router(user.router)
api_router.include_router(guide.router)
