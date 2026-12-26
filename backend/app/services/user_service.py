from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreateRequest
from app.core.security import hash_password



class UserService:
    
    def __init__(self, db:Session):
        self.db = db
        self.user_repository = UserRepository(db)
        
    def create_user(self, user_data: UserCreateRequest):
        
        existing_user = self.user_repository.get_by_email(user_data.email)
        
        if existing_user:
            raise ValueError("Email already registered")
        
        hashed_password = hash_password(user_data.password)
        
        try:
            user = self.user_repository.create(
                user_data,
                hashed_password
            )
            
            self.db.commit()
            self.db.refresh(user)
            
            return user
        
        except Exception:
            self.db.rollback()
            raise
        