from selenium.webdriver.common.by import By

field_from = [By.XPATH, '//input[@id="from"]']
field_to = [By.XPATH, '//input[@id="to"]']

pin_a = [By.CLASS_NAME, 'ymaps-2-1-79-route-pin__label-a']
pin_b = [By.CLASS_NAME, 'ymaps-2-1-79-route-pin__label-b']
pin_label = [By.CLASS_NAME, 'ymaps-2-1-79-route-pin__text']

rate_block = [By.XPATH, '//div[@class="type-picker shown"]']
rate_block_results = [By.CLASS_NAME, 'results-text']
order_block = [By.CLASS_NAME, 'form']

rate_type_opt = [By.XPATH, '//div[text()="Оптимальный"]']
rate_type_fast = [By.XPATH, '//div[text()="Быстрый"]']
rate_type_own = [By.XPATH, '//div[text()="Свой"]']
taxi_rates = [By.CLASS_NAME, 'tariff-cards']
taxi_rate_cards = [By.CLASS_NAME, 'tcard']
taxi_rate_active = [By.XPATH, '//div[@class="tcard active"]']
tcard_price = [By.XPATH, '//div[@class="tcard active"]//div[@class="tcard-price"]']
tcard_title = [By.CLASS_NAME, 'tcard-title']
rate_title = [By.CLASS_NAME, 'i-title']
rate_description = [By.CLASS_NAME, 'i-dPrefix']
rate_business = [By.XPATH, '//div[@class="tcard"]//div[text()="Рабочий"]']
rate_req = [By.CLASS_NAME, 'reqs-head']
laptop_switch = [By.XPATH, '//div[contains(text(), "Столик для ноутбука")]/following-sibling::div[contains(@class, "r-sw")]//span[contains(@class, "slider")]']

block_title = [By.CLASS_NAME, 'order-header-title']
order_block_timer = [By.CLASS_NAME, 'order-header-time']
waiting_block_number = [By.CLASS_NAME, 'number']
waiting_block_driver = [By.XPATH, '//div[@class="order-btn-group"]//div[@class="order-btn-rating"]']
block_button_cancel = [By.XPATH, '//div[@class="order-btn-group"]//div[text()="Отменить"]']
block_button_details = [By.XPATH, '//div[@class="order-btn-group"]//button[@class="order-button"]/following-sibling::div[text()="Детали"]/preceding-sibling::button']
order_details_block = [By.XPATH, '//div[contains(@class, "o-d") and contains(text(), "Стоимость")]']

transfer_types = [By.XPATH, '//div[@class="types-container"]/div[@class="type"]']
type_drive = [By.XPATH, '//div[@class="type drive"]']

taxi_button = [By.XPATH, '//button[text()="Вызвать такси"]']
book_button = [By.XPATH, '//button[text()="Забронировать"]']
i_button = [By.XPATH, '//button[@customclass="tcard-i"]']
order_button = [By.XPATH, '//button/span[text()="Ввести номер и заказать"]']

taxi_waiting = [By.CLASS_NAME, 'order-body']

form_phone = [By.CLASS_NAME, 'np-button']
form_pay_method = [By.CLASS_NAME, 'pp-button']
form_comment = [By.ID, 'comment']


