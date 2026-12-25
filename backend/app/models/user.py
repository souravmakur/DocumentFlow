import uuid
from datetime import datetime
from enum import Enum

from sqlalchemy import String, Boolean, DateTime, Enum as SQLAlchemyEnum
from sqlalchemy import Uuid
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

class UserRole(str, Enum):
    FUNCTIONAL_ADMIN = "FUNCTIONAL_ADMIN"
    CONTRIBUTOR = "CONTRIBUTOR"
    REVIEWER = "REVIEWER"
    MANAGER = "MANAGER"
    
class User(Base):
    __tablename__ = "users"
    
    id:Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key = True,
        default = uuid.uuid4
    )
    
    full_name: Mapped[str] = mapped_column(
        String(255),
        nullable = False
    )
    
    email: Mapped[str] = mapped_column(
        String(255),
        unique = True,
        index = True,
        nullable = False
    )
    
    hashed_password: Mapped[str] = mapped_column(
        String(255),
        nullable = False
    )
    
    role: Mapped[UserRole] = mapped_column(
        SQLAlchemyEnum(UserRole, name = "user_role"),
        nullable = False
    )
    
    is_active: Mapped[bool]= mapped_column(
        Boolean,
        default = True,
        nullable = False
    )
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone = True),
        default = datetime.utcnow,
        nullable = False
    )