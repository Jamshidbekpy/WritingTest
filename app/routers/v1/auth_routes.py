from fastapi import APIRouter
from ...dependencies import db_dependency
from ...schemas.user_schemas import UserIn, UserOut
from ...repositories.repositories import UserRepository
from ...services.services import UserService

router = APIRouter(
    prefix="/auth"
)


@router.post("/register/")
def register(user_in: UserIn, db:db_dependency) -> UserOut:
    repo = UserRepository(db)
    service = UserService(repo)
    
    return service.register(user_in)
    
    
    