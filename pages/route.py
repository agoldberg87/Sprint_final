from pages.base_page import BasePage
import allure
import locators
import re

class RoutePage(BasePage):

    @allure.step("Ввести маршрут")
    def enter_route(self, route_from, route_to):
        self.fill_field(locators.field_from, route_from)
        self.fill_field(locators.field_to, route_to)

    @allure.step("Проверить окно заказа")
    def check_order_window(self):
        self.is_visible(locators.block_title)
        self.is_visible(locators.order_block_timer)
        self.is_clickable(locators.block_button_cancel)
        self.is_clickable(locators.block_button_details)
        return True

    @allure.step("Проверить окно ожидания")
    def check_waiting_window(self):
        self.is_visible(locators.block_title)
        self.is_visible(locators.waiting_block_number)
        self.is_visible(locators.waiting_block_driver)
        self.is_clickable(locators.block_button_cancel)
        self.is_clickable(locators.block_button_details)
        return True
    
    @allure.step("Проверить форму заказа")
    def check_form_order(self):
        self.is_visible(locators.form_phone)
        self.is_visible(locators.form_pay_method)
        self.is_visible(locators.form_comment)
        self.is_visible(locators.rate_req)
        self.is_visible(locators.order_button)
        return True

    def get_order_timer_value(self):
        timer_element = self.find_element(locators.order_block_timer)
        self.setTimeout(2) # Выжидаем таймаут, т.к. время в блоке сразу после отображения может меняться
        timer_text = timer_element.text
        # Извлекаем секунды в формате MM:SS
        match = re.search(r'(\d+):(\d+)', timer_text)
        if match:
            seconds = int(match.group(2))
            return seconds
        else:
            # Если не удалось извлечь время, возвращаем значение по умолчанию в секундах
            return 35

    def get_tcard_price_value(self):
        price_element = self.find_element(locators.tcard_price)
        price_text = price_element.text
        
        match = re.search(r'(\d[\d\s]*)', price_text)
        if match:
            return match.group(1).replace(' ', '')
        else:
            raise ValueError(f"Не удалось найти числовое значение в тексте: '{price_text}'")