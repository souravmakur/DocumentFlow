from fastapi import  APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user import UserCreateRequest, UserResponse
from app.services.user_service import UserService

from app.core.dependencies import require_roles
from app.models.user import UserRole

router = APIRouter(prefix="/users", tags=["Users"])

@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_user(
    user_data: UserCreateRequest,
    db: Session = Depends(get_db),
    current_user = Depends(
        require_roles(UserRole.FUNCTIONAL_ADMIN)
    )
):
    user_service = UserService(db)

    try:
        return user_service.create_user(user_data)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )