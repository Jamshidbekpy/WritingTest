from abc import ABC, abstractmethod
from ..models import User

class AbctractUserRepository(ABC):
    @abstractmethod
    def create_user(self, email: str, hashed_password: str) -> User:
        pass
    
    
    

