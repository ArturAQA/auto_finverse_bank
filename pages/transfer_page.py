import os
from playwright.sync_api import Page
import allure
from pages.base_page import BasePage
from locators.transfer_locators import TransferLocators

class TransferPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.base_url = os.getenv("FINVERSE_BASE_URL", "https://finverse-bank.ru")
        self.url = f"{self.base_url}/transfer"
        
    def open_transfer_page(self):
        """Открывает страницу перевода"""
        with allure.step(f"Открываем страницу перевода: {self.url}"):
            self.open(self.url)
        return self    
        
    def click_transfer_by_card(self):
        """Кликнуть на кнопку 'По карте'"""
        self.page.get_by_test_id(TransferLocators.TAB_CARD).click()
        return self
    
    def click_transfer_by_email(self):
        """Кликнуть на кнопку 'По email'"""
        self.page.get_by_test_id(TransferLocators.TAB_EMAIL).click()
        return self
    
    def click_submit_button(self):
        """Кликнуть на кнопку оплаты/перевода"""
        self.page.get_by_test_id(TransferLocators.SUBMIT_BUTTON).click()
        return self
    
    def fill_required_fields_card_payment(self, amount: str, card_number: str, month: str, year: str, cvv_number: str):
        """Заполнить обязательные поля формы оплаты по карте"""
        self.page.get_by_test_id(TransferLocators.AMOUNT_INPUT).fill(amount)
        self.page.get_by_test_id(TransferLocators.CARD_NUMBER_INPUT).fill(card_number)
        self.page.get_by_test_id(TransferLocators.EXPIRY_MONTH_INPUT).fill(month)
        self.page.get_by_test_id(TransferLocators.EXPIRY_YEAR_INPUT).fill(year)
        self.page.get_by_test_id(TransferLocators.CVV_INPUT).fill(cvv_number)
        return self
    
    def fill_required_fields_email_transfer(self, recipient_email: str, amount: str):
        """Заполнить обязательные поля формы перевода по email"""
        self.page.get_by_test_id(TransferLocators.RECIPIENT_EMAIL_INPUT).fill(recipient_email)
        self.page.get_by_test_id(TransferLocators.AMOUNT_INPUT).fill(amount)
        return self
    
    def fill_comment_field(self, comment: str):
        """Заполнить назначение/комментарий к переводу"""
        self.page.get_by_test_id(TransferLocators.COMMENT_INPUT).fill(comment)
        return self
    
    