import allure
from playwright.sync_api import Page, expect
from pages.transfer_page import TransferPage
from pages.dashboard_page import DashboardPage
from locators.dashboard_locators import CardRevealLocators

@allure.title("Успешная оплата по валидным реквизитам карты")
@allure.feature("Оплата по карте")
def test_successful_card_payment(card_details):
    page = card_details["page"]
    transfer_page = TransferPage(page)
    
    with allure.step("Переходим в раздел оплаты картой"):
        transfer_page.open_transfer_page()
        
    with allure.step("Заполняем реквизиты карты"):
        transfer_page.fill_required_fields_card_payment(
            amount="100",
            card_number=card_details["number"],
            cvv_number=card_details["cvv"],
            month=card_details["month"],
            year=card_details["year"]
        )
        
    with allure.step("Нажимаем кнопку Оплатить"):
        transfer_page.click_submit_button()
        
    with allure.step("Проверяем сообщение об успешной оплате"):
        expect(page.locator("div.alert.alert-success")).to_be_visible()
        
@allure.title("Попытка совершить оплату при недостатке средств")
@allure.feature("Оплата по карте")
def test_payment_with_lack_of_balance(card_page: Page):
    transfer_page = TransferPage(card_page)
    dashboard_page = DashboardPage(card_page)
    
    with allure.step("Открываем модалку карты, считываем реквизиты, закрываем модалку"):
        dashboard_page.click_card()
        dashboard_page.click_card_reveal_button()
        number = card_page.get_by_test_id(CardRevealLocators.NUMBER_VALUE).inner_text().replace(" ", "")
        cvv = card_page.get_by_test_id(CardRevealLocators.CVV_VALUE).inner_text()
        expiry = card_page.locator(CardRevealLocators.EXPIRY_VALUE).inner_text()
        month, year = expiry.split("/")
        dashboard_page.click_modal_close_button()
        
    with allure.step("Переходим в раздел трансферов"):
        transfer_page.open_transfer_page()
        
    with allure.step("Заполняем реквизиты карты"):
        transfer_page.fill_required_fields_card_payment(
            amount="50",
            card_number=number,
            cvv_number=cvv,
            month=month,
            year=year
        )
        
    with allure.step("Нажимаем кнопку Оплатить"):
        transfer_page.click_submit_button()
        
    with allure.step("Провереям сообщение, что оплата не прошла"):
        expect(card_page.locator("div.alert.alert-danger")).to_be_visible()
        
@allure.title("Попытка совершить оплату с неверным CVV")
@allure.feature("Оплата по карте")
def test_payment_with_invalid_cvv(card_details):
    page = card_details["page"]
    transfer_page = TransferPage(page)
    
    with allure.step("Переходим в раздел оплаты картой"):
        transfer_page.open_transfer_page()
        
    with allure.step("Заполняем реквизиты карты, подменив cvv номер"):
        transfer_page.fill_required_fields_card_payment(
            amount="100",
            card_number=card_details["number"],
            cvv_number="999",
            month=card_details["month"],
            year=card_details["year"]
        )
        
    with allure.step("Нажимаем на кнопку Оплатить"):
        transfer_page.click_submit_button()
        
    with allure.step("Проверяем сообщение, что оплата не прошла"):
        expect(page.locator("div.alert.alert-danger")).to_be_visible()
        
@allure.title("Попытка совершить оплату с невалидным сроком действия")
@allure.feature("Оплата по карте")
def test_payment_with_invalid_expiry(card_details):
    page = card_details["page"]
    transfer_page = TransferPage(page)
    
    with allure.step("Переходим в раздел оплаты картой"):
        transfer_page.open_transfer_page()
        
    with allure.step("Заполняем реквизиты карты, подменив месяц на 13"):
        transfer_page.fill_required_fields_card_payment(
            amount="100",
            card_number=card_details["number"],
            cvv_number=card_details["cvv"],
            month="13",
            year=card_details["year"]
        )
        
    with allure.step("Нажимаем на кнопку Оплатить"):
        transfer_page.click_submit_button()
        
    with allure.step("Проверяем сообщение, что оплата не прошла"):
        expect(page.locator("div.alert.alert-danger")).to_be_visible()        