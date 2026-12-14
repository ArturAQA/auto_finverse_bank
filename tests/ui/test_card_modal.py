import re
import allure
from playwright.sync_api import Page, expect
from pages.dashboard_page import DashboardPage
from locators.dashboard_locators import CardRevealLocators

@allure.title("При нажатии на карту открывается модальное окно карты")
@allure.feature("Действия с модальным окном карты")
def test_open_card_modal(card_page: Page):
    dashboard_page = DashboardPage(card_page)
    
    with allure.step("Кликаем по карте"):
        dashboard_page.click_card()
        
    with allure.step("Проверяем, что открылось модальное окно карты"):
        expect(card_page.get_by_test_id(CardRevealLocators.MODAL)).to_be_visible()
        
@allure.title("Модальное окно закрывается кликом на крестик")
@allure.feature("Действия с модальным окном карты")
def test_close_card_modal_by_button(card_page: Page):
    dashboard_page = DashboardPage(card_page)
    
    with allure.step("Кликаем по карте"):
        dashboard_page.click_card()
        
    with allure.step("Кликаем на крестик"):
        dashboard_page.click_modal_close_button()
        
    with allure.step("Проверяем, что окно не отображается"):
        expect(card_page.get_by_test_id(CardRevealLocators.MODAL)).not_to_be_visible()
        
@allure.title("Модальное окно закрывается клавишей Escape")
@allure.feature("Действия с модальным окном карты")
def test_close_card_modal_by_esc(card_page: Page):
    dashboard_page = DashboardPage(card_page)
    
    with allure.step("Кликаем по карте"):
        dashboard_page.click_card()
        
    with allure.step("Нажимаем на клавишу Esc"):
        card_page.keyboard.press("Escape")
        
    with allure.step("Проверяем, что окно не отображается"):
        expect(card_page.get_by_test_id(CardRevealLocators.MODAL)).not_to_be_visible()
        
@allure.title("Модальное окно закрывается кликом в молоко")
@allure.feature("Действия с модальным окном карты")
def test_close_card_modal_by_click_outside(card_page: Page):
    dashboard_page = DashboardPage(card_page)
    
    with allure.step("Кликаем по карте"):
        dashboard_page.click_card()
        
    with allure.step("Кликаем мимо окна"):
        dashboard_page.click_outside_modal()
        
    with allure.step("Проверяем, что окно не отображается"):
        expect(card_page.get_by_test_id(CardRevealLocators.MODAL)).not_to_be_visible()
        
@allure.title("Успешное раскрытие данных карты")
@allure.feature("Действия с модальным окном карты")
def test_reveal_card_data(card_page: Page):
    dashboard_page = DashboardPage(card_page)

    with allure.step("Кликаем по карте"):
        dashboard_page.click_card()

    with allure.step("Кликаем на кнопку Показать данные"):
        dashboard_page.click_card_reveal_button()

    with allure.step("Проверяем, что отобразился CVV номер"):
        expect(card_page.get_by_test_id(CardRevealLocators.CVV_VALUE)).to_be_visible()

    with allure.step("Проверяем, что номер карты отображается в виде 16 цифр"):
        expect(card_page.get_by_test_id(CardRevealLocators.NUMBER_VALUE)).to_have_text(
            re.compile(r"\d{4}\s\d{4}\s\d{4}\s\d{4}")
        )

@allure.title("Успешное скрытие данных карты")
@allure.feature("Действия с модальным окном карты")
def test_hide_card_data(card_page: Page):
    dashboard_page = DashboardPage(card_page)
    
    with allure.step("Кликаем по карте"):
        dashboard_page.click_card()
        
    with allure.step("Кликаем на кнопку Показать данные"):
        dashboard_page.click_card_reveal_button()
        
    with allure.step("Кликаем на кнопку Скрыть номер"):
        dashboard_page.click_card_hide_button()
        
    with allure.step("Проверяем, что cvv номер НЕ отображается"):
        expect(card_page.get_by_test_id(CardRevealLocators.CVV_VALUE)).not_to_be_visible()
        
    with allure.step("Проверяем, что первые 12 цифр номера карты отображаются в виде звездочек"):
        expect(card_page.get_by_test_id(CardRevealLocators.NUMBER_VALUE)).to_have_text(
                    re.compile(r"\*{4}\s\*{4}\s\*{4}\s\d{4}")
                )
        
@allure.title("Успешное копирование номера карты")
@allure.feature("Действия с модальным окном карты")
def test_copy_card_number(card_page: Page):
    dashboard_page = DashboardPage(card_page)
    
    with allure.step("Кликаем по карте"):
        dashboard_page.click_card()
            
    with allure.step("Кликаем на кнопку Показать данные"):
        dashboard_page.click_card_reveal_button()
    
    with allure.step("Кликаем на кнопку Копировать номер"):
        dashboard_page.click_copy_number_button()
        
        clipboard_text = card_page.evaluate("navigator.clipboard.readText()")
        
    with allure.step("Проверяем, что номер скопировался и совпадает с номером карты"):
        card_number = card_page.get_by_test_id(CardRevealLocators.NUMBER_VALUE).inner_text()
        assert clipboard_text == card_number.replace(" ", "")