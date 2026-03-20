from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["用户管理"])


@router.get("/me")
async def get_current_user():
    return {"user_id": "demo"}


@router.post("/register")
async def register():
    return {"status": "success"}
