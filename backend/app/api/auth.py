from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.auth import LoginRequest
from app.services.auth_service import AuthService

from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.user import UserResponse


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
def login(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):
    auth_service = AuthService(db)
    
    try:
        return auth_service.login(
            login_data.email,
            login_data.password
        )
    except ValueError as error:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = str(error)
        )
        
@router.get("/me", response_model = UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user