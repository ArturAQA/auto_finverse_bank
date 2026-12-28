import pytest
import allure
from uuid import UUID
from datetime import datetime
from decimal import Decimal
from config import get_credentials

@pytest.mark.smoke
@pytest.mark.api
@allure.title("Валидация контракта профиля")
@allure.feature("API: профиль")
def test_my_profile(api_client):
    response = api_client.me()
    
    with allure.step("Проверка HTTP-ответа"):
        assert response.status_code == 200
    
    profile = response.json()
    
    with allure.step("Проверка контракта профиля"):
        for field in ("id", "email", "full_name", "role", "is_active", "created_at"):
            assert field in profile
        UUID(profile["id"])
        assert isinstance(profile["full_name"], str)
        assert profile["role"] in {"USER", "ADMIN"}
        assert profile["is_active"] is True
        email, _ = get_credentials()
        assert isinstance(profile["email"], str)
        assert "@" in profile["email"]
        assert profile["email"] == email
        datetime.fromisoformat(profile["created_at"])

    
def test_account_owner(api_client):
    profile_response = api_client.me()
    assert profile_response.status_code == 200
    profile = profile_response.json()
    
    response = api_client.account()
    assert response.status_code == 200
    account = response.json()
    
    assert account["user_id"] == profile["id"]
    assert account["currency"] == "RUB"
    assert isinstance(account["balance"], str)
    assert Decimal(account["balance"]) >= 0