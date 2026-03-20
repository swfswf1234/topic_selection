from fastapi import APIRouter, Body
from typing import Optional

router = APIRouter(prefix="/guide", tags=["用户指南"])

GUIDE_DOCS = {
    "如何开始选题": "首先明确您的研究兴趣和动机...",
    "选题的基本原则": "1. 创新性 2. 可行性 3. 价值性...",
    "如何评估研究方向": "考虑：技术成熟度、团队能力、潜在影响...",
}


@router.get("/search")
async def search_guide(q: str):
    results = [k for k in GUIDE_DOCS.keys() if q.lower() in k.lower()]
    return {"results": results}


@router.get("/{topic}")
async def get_guide(topic: str):
    content = GUIDE_DOCS.get(topic, "未找到相关指南")
    return {"topic": topic, "content": content}
