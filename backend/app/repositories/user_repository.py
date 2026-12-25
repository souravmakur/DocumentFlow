from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreateRequest


class UserRepository:
    
    def __init__(self, db: Session):
        self.db = db
        
    def create(self, user_data: UserCreateRequest, hashed_password: str) -> User:
        
        user = User(
            full_name = user_data.full_name,
            email = user_data.email,
            hashed_password= hashed_password,
            role = user_data.role
        )
        
        self.db.add(user)
        self.db.flush()
        
        return user 
    
def get_all(self) -> list[User]:
    return self.db.query(User).all()

def get_by_id(self, user_id) -> User | None:
    return self.db.query(User).filter(User.id == user_id).first()

def get_by_email(self, email: str) -> User | None:
    return self.db.query(User).filter(User.email == email).first()

