import pytest
import allure
from uuid import UUID
from datetime import datetime
from decimal import Decimal

@pytest.mark.api
@allure.title("Валидация контракта истории платежей (GET /payments/my)")
@allure.feature("API: История платежей")
def test_payment_history_contract(api_client):
    with allure.step("Запрашиваем первую страницу истории платежей"):
        response = api_client.payments(page=1, per_page=20)
        assert response.status_code == 200
        
    body = response.json()
    
    with allure.step("Проверяем структуру объекта пагинации"):
        assert isinstance(body["items"], list)
        assert isinstance(body["total"], int) and body["total"] >= 0
        assert body["page"] == 1
        assert body["per_page"] == 20
        assert len(body["items"]) <= 20
        
    with allure.step("Проверяем контракт и безопасность каждого платежа в списке"):
        for payment in body["items"]:
            UUID(payment["paymentId"])
            assert isinstance(payment["amount"], str)
            assert Decimal(payment["amount"]) > 0
            assert payment["currency"] == "RUB"
            assert "card_number" not in payment
            assert "cvv" not in payment