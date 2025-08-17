from abc import ABC, abstractmethod
from ..schemas.user_schemas import UserIn, UserOut

class AbctractUserService(ABC):
    @abstractmethod
    def register(self, user_in:UserIn) -> UserOut:
        pass
    
    # def login(self)