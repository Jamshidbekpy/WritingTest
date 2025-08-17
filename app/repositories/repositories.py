from .interfaces import AbctractUserRepository
from sqlalchemy.orm import Session
from ..models import User


class UserRepository(AbctractUserRepository):
    def __init__(self, db:Session):
        self.db = db
    
    def create_user(self, email, hashed_password):
        user = User(email=email, hashed_password=hashed_password)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user
    
        
        
        
        