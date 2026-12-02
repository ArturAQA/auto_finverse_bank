import allure
import pytest
from playwright.sync_api import Page, expect
from pages.transfer_page import TransferPage
from utils.data_generators import generate_user_fullname

@allure.title("Успешный перевод средств по email")
@allure.feature("Денежные переводы")
def test_successful_transfer_by_email(recipient_email: str, logged_in_page: Page):
    transfer_page = TransferPage(logged_in_page)
        
    with allure.step("Выполняем перевод на email получателя"):
        transfer_page.open_transfer_page()
        transfer_page.click_transfer_by_email()
        transfer_page.fill_required_fields_email_transfer(
            recipient_email=recipient_email,
            amount="100"
        )
        transfer_page.click_submit_button()
        
    with allure.step("Проверяем сообщение об успешном переводе"):
        expect(logged_in_page.locator("div.alert.alert-success")).to_be_visible()
        
@allure.title("Попытка перевода на несуществующий email")
@allure.feature("Денежные переводы")
def test_transfer_to_fake_email(logged_in_page: Page):
    transfer_page = TransferPage(logged_in_page)
    
    with allure.step("Переходим в раздел переводов по email"):
        transfer_page.open_transfer_page()
        transfer_page.click_transfer_by_email()
        
    with allure.step("Выполняем перевод на несуществующий email"):
        fake_recipient = generate_user_fullname()
        transfer_page.fill_required_fields_email_transfer(
            recipient_email=fake_recipient["email"],
            amount="100"
        )
        transfer_page.click_submit_button()
        
    with allure.step("Проверям сообщение о том, что пользователь не найден"):
        expect(logged_in_page.locator("div.alert.alert-danger")).to_be_visible()
        
@pytest.mark.parametrize("invalid_amount", [
    "-100",
    "0",
    "100.254"
], ids=["отрицательная сумма", "ноль", "три цифры после запятой"])
@allure.title("Попытка перевода невалидной суммы")
@allure.feature("Денежные переводы")
def test_invalid_amount_transfer(recipient_email: str, logged_in_page: Page, invalid_amount):
    transfer_page = TransferPage(logged_in_page)
            
    with allure.step("Выполняем перевод на email получателя с невалидной суммой"):
        transfer_page.open_transfer_page()
        transfer_page.click_transfer_by_email()
        transfer_page.fill_required_fields_email_transfer(
            recipient_email=recipient_email,
            amount=invalid_amount
            )
        transfer_page.click_submit_button()
        
    with allure.step("Проверяем сообщение о том, что сумма не соответствует требованиям"):
        expect(logged_in_page.locator("div.alert.alert-danger")).to_be_visible()