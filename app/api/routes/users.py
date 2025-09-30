from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_current_user_from_request
from app.db.session import get_db


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me")
def read_me(current_user = Depends(get_current_user_from_request)):
    return {"id": current_user.id, "email": current_user.email}