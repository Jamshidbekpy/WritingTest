import pytest
from unittest.mock import MagicMock
from passlib.hash import argon2

from app.services.services import UserService
from app.schemas.user_schemas import UserIn, UserOut
from app.models import User



def test_register_user_service():
    # 1. Fake repo (mock qilyapmiz)
    mock_repo = MagicMock()
    
    # 2. Input user
    user_in = UserIn(email="test@example.com", password="strongpass123")

    # 3. Repository create_user qaytaradigan fake User object
    fake_user = User(
        id=1,
        email="test@example.com",
        hashed_password=argon2.hash("strongpass123"),
        is_admin=False,
        is_active=True
    )
    mock_repo.create_user.return_value = fake_user

    # 4. Service yaratamiz
    service = UserService(repo=mock_repo)

    # 5. register chaqiramiz
    result = service.register(user_in)

    # 6. Asserts
    assert isinstance(result, UserOut)
    assert result.email == "test@example.com"

    # 7. repo.create_user chaqirilganini tekshiramiz
    mock_repo.create_user.assert_called_once()
    args, kwargs = mock_repo.create_user.call_args
    assert kwargs["email"] == "test@example.com"
    assert argon2.verify("strongpass123", kwargs["hashed_password"])
