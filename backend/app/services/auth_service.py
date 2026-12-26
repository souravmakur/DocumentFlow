from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.core.security import verify_password, create_access_token


class AuthService:

    def __init__(self, db: Session):
        self.user_repository = UserRepository(db)
        
    def login(self, email: str, password: str):
        user = self.user_repository.get_by_email(email)
        
        if not user:
            raise ValueError("Invalid email or password")
        
        if not verify_password(password, user.hashed_password):
            raise ValueError("Invalid email or password")
        
        if not user.is_active:
            raise ValueError("Account is inactive")
        
        access_token = create_access_token({
            "sub": str(user.id)
        })
        
        return {
        "access_token": access_token,
        "token_type": "bearer"
         }