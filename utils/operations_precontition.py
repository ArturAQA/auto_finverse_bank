import os

def get_card_data(client):
    """Получает полные реквизиты назначенной тестовой карты по API"""
    card_id = os.environ["FINVERSE_CARD_ID"]
    response = client.request("accounts", "GET", f"/cards/{card_id}/reveal")
    response.raise_for_status()
    return response.json()