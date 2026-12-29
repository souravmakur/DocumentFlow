from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from uuid import UUID

from app.db.session import get_db
from app.core.security import decode_access_token
from app.repositories.user_repository import UserRepository

from app.models.user import User, UserRole


oauth2_scheme = OAuth2PasswordBearer(tokenUrl = "/api/v1/auth/login")

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    user_id = decode_access_token(token)
    
    if not user_id:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Invalid or expired token"
        )
        
    try:
        user_id = UUID(user_id)
    except ValueError:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail= "Invalid token"
        )
        
    user_repository = UserRepository(db)
    user = user_repository.get_by_id(user_id)
    
    if not user or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail = "User not found or inactive"
        )
        
    return user 

def require_roles(*allowed_roles: UserRole):
    
    def check_role(
        current_user: User = Depends(get_current_user)
    ):
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code = status.HTTP_405_FORBIDDEN,
                detail= "Insufficient permission"
            )
        return current_user
    return check_role


        