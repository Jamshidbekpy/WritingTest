from sqlalchemy import Boolean, Integer, func, DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .database import Base

class TimeStampMixin:
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), default=func.now())
    updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), default=func.now(), onupdate=func.now())
    is_active: Mapped[Boolean] = mapped_column(Boolean, default=True)
    

class User(TimeStampMixin, Base):
    __tablename__="users"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(100), nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(100), nullable=False)
    is_admin:Mapped[bool] = mapped_column(Boolean, default=False)
    fullname: Mapped[str] = mapped_column(String(100), nullable=True)
    avatar:Mapped[str] = mapped_column(String(255), nullable=True)
    is_deleted:Mapped[bool] = mapped_column(Boolean, default=False)
    


    
    

    
    
    
    
    
    

__all_ = [
    "User",
]