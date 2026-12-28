import allure
import pytest
import re
from dotenv import load_dotenv
from playwright.sync_api import Page, expect
from locators.header_locators import HeaderLocators
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.dashboard_page import DashboardPage, CardRevealLocators
from utils.video_recording import attach_video
from utils.data_generators import generate_user_fullname
from api.client import ApiClient
from config import get_credentials

load_dotenv()

@pytest.fixture()
def context(browser):
    """Создаем контекст с фиксированным разрешением экрана и записью видео"""
    ctx = browser.new_context(
        viewport={"width": 1280, "height": 720},
        record_video_dir="videos/",
        permissions=["clipboard-read", "clipboard-write"],
    )
    yield ctx
    ctx.close()

@pytest.fixture()
def page(context, request):
    """Новая вкладка для каждого теста"""
    pg = context.new_page()
    yield pg
    pg.close()
    
    # Используем твою функцию из курса при падении теста
    rep_call = getattr(request.node, "rep_call", None)
    if rep_call and rep_call.failed:
        attach_video(pg)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для создания скриншотов при падении теста"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page") or item.funcargs.get("logged_in_page")
        if page:
            allure.attach(
                page.screenshot(),
                name="screenshot",
                attachment_type=allure.attachment_type.PNG
            )

@pytest.fixture()
def logged_in_page(page):
    """Фикстура для автоматической авторизации перед тестом"""
    login_page = LoginPage(page)
    login_page.open_login_page()
    login_page.login_with_env_credentials()
    expect(page.get_by_test_id(HeaderLocators.LOGOUT_BUTTON)).to_be_visible()
    return page

@pytest.fixture()
def card_page(page: Page):
    """Фикстура: регистрирует нового юзера, открывает счёт и выпускает свежую карту"""
    register_page = RegisterPage(page)
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    
    user = generate_user_fullname()
    register_page.open_register_page().register_new_user(
        fullname=user["fullname"],
        email=user["email"],
        password=user["password"]
    )
    login_page.login_with_custom_credentials(
        email=user["email"],
        password=user["password"]
    )
    dashboard_page.open_account().click_issue_card_button().confirm_issue_card().save_card()
    
    return page

@pytest.fixture()
def recipient_email(page: Page):
    """Создает получателя со счетом"""
    register_page = RegisterPage(page)
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    
    recipient = generate_user_fullname()
    register_page.open_register_page().register_new_user(
        fullname=recipient["fullname"],
        email=recipient["email"],
        password=recipient["password"]
    )
    login_page.login_with_custom_credentials(
        email=recipient["email"],
        password=recipient["password"]
    )
    dashboard_page.open_account().click_logout_button()
    return recipient["email"]

@pytest.fixture()
def card_details(logged_in_page: Page):
    """Выпускает свежую карту на аккаунте с балансом, считывает реквизиты и закрывает модалку"""
    dashboard_page = DashboardPage(logged_in_page)
    
    # 1. Выпускаем свежую карту
    dashboard_page.click_issue_card_button().confirm_issue_card().save_card()
    
    # 2. Открываем модалку карты и раскрываем реквизиты
    dashboard_page.click_card()
    dashboard_page.click_card_reveal_button()
    
    number_locator = logged_in_page.get_by_test_id(CardRevealLocators.NUMBER_VALUE)
    expect(number_locator).to_have_text(re.compile(r"\d{4}\s\d{4}\s\d{4}\s\d{4}"))
    
    number = number_locator.inner_text().replace(" ", "")
    cvv = logged_in_page.get_by_test_id(CardRevealLocators.CVV_VALUE).inner_text()
    expiry = logged_in_page.locator(CardRevealLocators.EXPIRY_VALUE).inner_text()
    month, year = expiry.split("/")
    
    dashboard_page.click_modal_close_button()
    
    return {
        "page": logged_in_page,
        "number": number,
        "cvv": cvv,
        "month": month,
        "year": year
    }
    
@pytest.fixture
def api_client():
    """Авторизованный API-клиент с диагностикой ошибок при закрытии сессии"""
    client = ApiClient()
    try:
        email, password = get_credentials()
        client.login(email, password)
        yield client
    finally:
        try:
            if client.token:
                client.logout().raise_for_status()
        except Exception as exc:
            print(f"\n[TEARDOWN WARNING] Не удалось завершить сессию (/auth/logout): {exc}")
        finally:
            client.close()
