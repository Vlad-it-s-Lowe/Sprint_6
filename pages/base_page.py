from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Переход по URL: {url}")
    def navigate(self, url):
        self.driver.get(url)

    @allure.step("Получение текущего URL страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Поиск элемента: {locator} с таймаутом {timeout} секунд")
    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Скролл к элементу: {locator}")
    def scroll_into_view(self, locator):
        self.driver.execute_script("arguments[0].scrollIntoView()", locator)

    @allure.step("Ожидание видимости элемента: {locator} с таймаутом {timeout} секунд")
    def wait_for_element(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Клик по элементу: {locator} с таймаутом {timeout} секунд")
    def click_element(self, locator, timeout=10):
        self.find_element(locator, timeout).click()

    @allure.step("Ввод текста '{text}' в элемент: {locator} с таймаутом {timeout} секунд")
    def enter_text1(self, locator, text, timeout=10):
        self.find_element(locator, timeout).send_keys(text)

    @allure.step("Проверка отображения панели подтверждения заказа: {locator}")
    def panel_confirm_order_is_displayed(self, locator):
        panel_confirm_order = WebDriverWait(self.driver, 20).until(EC.visibility_of_element_located(locator))
        return panel_confirm_order.is_displayed()

    @allure.step("Переключение на новое окно")
    def switch_to_new_window(self):
        window_handles = self.driver.window_handles
        if len(window_handles) > 1:
            self.driver.switch_to.window(window_handles[1])
        else:
            raise Exception("Нет дополнительного окна для переключения")