from fastapi import Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.core.security import decode_access_token
from app.db import models


def get_current_user_from_request(request: Request, db: Session = Depends(get_db)):
    # The auth middleware sets request.state.user if token is valid
    user = getattr(request.state, "user", None)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
    # Optionally refresh user from DB if you have only id in the state
    if isinstance(user, int):
        user = db.query(models.User).filter(models.User.id == user).first()
        if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user