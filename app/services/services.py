from .interfaces import AbctractUserService
from ..schemas.user_schemas import UserIn, UserOut
from ..repositories.repositories import UserRepository
from ..utils import hash_password, verify_password


class UserService(AbctractUserService):
    def __init__(self, repo: UserRepository):
        self.repo = repo
    
    def register(self, user_in: UserIn) -> UserOut:
        hashed_password = hash_password(user_in.password)
        user = self.repo.create_user(email=user_in.email, hashed_password=hashed_password)
        return UserOut(email=user.email)
    
    


