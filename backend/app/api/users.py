from fastapi import  APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user import UserCreateRequest, UserResponse
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model = UserResponse, status_code= status.HTTP_201_CREATED)
def create_user(
    user_data : UserCreateRequest,
    db: Session = Depends(get_db)
):
    user_service = UserService(db)
    
    try:
        return user_service.create_user(user_data)
    
    except ValueError as error:
        raise HTTPException(
            status_code= status.HTTP_409_CONFLICT,
            detail = str(error)
        )
        