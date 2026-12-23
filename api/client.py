import requests
from config import AUTH_URL, ACCOUNTS_URL, PAYMENT_URL


class ApiClient:
    def __init__(self):
        self.session = requests.Session()
        self.token = None
        self.urls = {
            "auth": AUTH_URL,
            "accounts": ACCOUNTS_URL,
            "payment": PAYMENT_URL,
        }

    def request(self, service, method, path, **kwargs):
        headers = dict(kwargs.pop("headers", {}))
        if self.token:
            headers.setdefault("Authorization", f"Bearer {self.token}")
        return self.session.request(
            method,
            self.urls[service] + path,
            headers=headers,
            timeout=10,
            **kwargs,
        )

    def login(self, email, password):
        response = self.request(
            "auth",
            "POST",
            "/auth/login",
            json={"email": email, "password": password},
        )
        response.raise_for_status()
        pair = response.json()
        self.token = pair["access_token"]
        return pair

    def register(self, payload):
        return self.request("auth", "POST", "/auth/register", json=payload)

    def me(self):
        return self.request("auth", "GET", "/auth/me")

    def account(self):
        return self.request("accounts", "GET", "/accounts/my")

    def cards(self):
        return self.request("accounts", "GET", "/accounts/my/cards")

    def payments(self, page=1, per_page=20):
        return self.request(
            "payment",
            "GET",
            "/payments/my",
            params={"page": page, "per_page": per_page},
        )

    def logout(self):
        response = self.request("auth", "POST", "/auth/logout")
        if response.ok:
            self.token = None
        return response

    def close(self):
        self.session.close()
