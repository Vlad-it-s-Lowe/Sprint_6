import allure

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage
from tests.test_data import URLCollection


class OrderPageScooter(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Открываем страницу заказа самоката: {URLCollection.SCOOTER_ORDER_PAGE}")
    def open_order_page(self):
        self.navigate(URLCollection.SCOOTER_ORDER_PAGE)

    @allure.step('Ждём загрузки страницы заказа: {OrderPageLocators.PANEL_ORDER}')
    def wait_for_load_order_page(self):
        self.wait_for_element(OrderPageLocators.PANEL_ORDER)

    @allure.step("Вводим имя: {text}")
    def enter_first_name(self, text):
        self.enter_text1(OrderPageLocators.INPUT_FIRST_NAME_FIELD, text) #  Используем метод enter_text из BasePage

    @allure.step("Вводим фамилию: {text}")
    def enter_second_name(self, text):
        self.enter_text1(OrderPageLocators.INPUT_SECOND_NAME_FIELD, text) #  Используем метод enter_text из BasePage

    @allure.step("Вводим адрес: {text}")
    def enter_address(self, text):
        self.enter_text1(OrderPageLocators.INPUT_ADDRESS_FIELD, text) #  Используем метод enter_text из BasePage

    @allure.step("Вводим станцию метро: {text}")
    def enter_metro_station(self, text):
         self.enter_text1(OrderPageLocators.INPUT_METRO_STATION_SEARCH, text) #  Используем метод enter_text из BasePage

    @allure.step("Выбираем станцию метро из селектора: {locator}")
    def choose_metro_station(self, locator):
        self.find_element(locator).click()

    @allure.step("Вводим номер телефона: {text}")
    def enter_phone_number(self, text):
        self.enter_text1(OrderPageLocators.INPUT_PHONE_NUMBER_FIELD, text) #  Используем метод enter_text из BasePage

    @allure.step('Нажимаем на кнопку "Далее": {OrderPageLocators.BUTTON_NEXT}')
    def click_button_next(self):
        self.find_element(OrderPageLocators.BUTTON_NEXT).click()

    @allure.step("Вводим дату доставки: {text}")
    def enter_delivery_date(self, text):
        self.enter_text1(OrderPageLocators.INPUT_DELIVERY_DATE, text)  #  Используем метод enter_text из BasePage

    @allure.step("Выбираем нужную дату в календаре: {locator}")
    def select_delivery_date(self, locator):
        self.find_element(locator).click()

    @allure.step('Нажимаем "Срок аренды": {OrderPageLocators.SELECT_RENTAL_PERIOD}')
    def click_to_select_rental_period(self):
        self.find_element(OrderPageLocators.SELECT_RENTAL_PERIOD).click()

    @allure.step("Выбираем срок аренды: {locator}")
    def choose_rental_period(self, locator):
        self.find_element(locator).click()

    @allure.step("Выбираем цвет самоката: {locator}")
    def choose_scooter_color(self, locator):
        self.find_element(locator).click()

    @allure.step("Пишем комментарий курьеру: {text}")
    def enter_comment_for_courier(self, text):
         self.enter_text1(OrderPageLocators.INPUT_COMMENT_FOR_COURIER, text) #  Используем метод enter_text из BasePage

    @allure.step('Нажимаем на кнопку "Заказать": {OrderPageLocators.BUTTON_MAKE_AN_ORDER}')
    def click_make_an_order(self):
        self.find_element(OrderPageLocators.BUTTON_MAKE_AN_ORDER).click()

    @allure.step("Ждём загрузки окна подтверждения заказа: {OrderPageLocators.PANEL_CONFIRMATION_TO_ORDER}")
    def wait_for_load_confirmation_order(self):
        self.wait_for_element(OrderPageLocators.PANEL_CONFIRMATION_TO_ORDER)

    @allure.step('Нажимаем "Да" чтобы подтвердить заказ: {OrderPageLocators.BUTTON_YES}')
    def click_button_yes_to_confirm_order(self):
        self.find_element(OrderPageLocators.BUTTON_YES).click()

    @allure.step("Ждём загрузки окна об успешном заказе: {OrderPageLocators.PANEL_SUCCESSFUl_ORDER}")
    def wait_for_load_successful_order(self):
        self.wait_for_element(OrderPageLocators.PANEL_SUCCESSFUl_ORDER)

    @allure.step('Ждём загрузки элемента: {locator}')
    def wait_for_load_element(self, locator):
        self.wait_for_element(locator)

    @allure.step('Скроллим до нужного элемента: {locator}')
    def scroll_to_element(self, locator):
        self.scroll_into_view(locator)

    @allure.step("Проверка отображения подтверждения успешного заказа")
    def successful_order_is_displayed(self):
        return self.panel_confirm_order_is_displayed(OrderPageLocators.PANEL_SUCCESSFUl_ORDER)

    @allure.step("Нажимаем на логотип 'Самокат': {OrderPageLocators.BUTTON_LOGO_SCOOTER}")
    def click_button_logo_scooter(self):
        self.find_element(OrderPageLocators.BUTTON_LOGO_SCOOTER).click()

    @allure.step("Нажимаем на логотип 'Яндекс': {OrderPageLocators.BUTTON_LOGO_YANDEX}")
    def click_button_logo_yandex(self):
        self.find_element(OrderPageLocators.BUTTON_LOGO_YANDEX).click()

    @allure.step("Получаем текущий адрес страницы")
    def get_my_current_url(self):
        return self.get_current_url()