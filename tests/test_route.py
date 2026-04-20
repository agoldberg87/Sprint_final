import allure
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pages.route import RoutePage
import data
import locators
import pytest

class TestRoute:
    @allure.title('Отрисовка маршрута')
    def test_show_route(self, driver):
        route_page = RoutePage(driver)
        route_page.enter_route(data.address_a, data.address_b)

        assert route_page.is_visible(locators.pin_a)
        assert route_page.is_visible(locators.pin_b)
        
        labels = route_page.find_elements(locators.pin_label)
        label_texts = [label.text for label in labels]

        assert data.address_a in label_texts
        assert data.address_b in label_texts


    @allure.title('Отрисовка блока маршрута')
    def test_show_route_block(self, driver):
        route_page = RoutePage(driver)
        route_page.enter_route(data.address_a, data.address_b)

        assert route_page.is_visible(locators.rate_block)


    @allure.title('Отрисовка блока маршрута c дублирующимся адресом')
    def test_show_route_block_with_duplicate_address(self, driver):
        route_page = RoutePage(driver)
        route_page.enter_route(data.address_a, data.address_a)

        assert route_page.is_visible(locators.rate_block)
        assert data.free_plan in route_page.get_text(locators.rate_block_results)

    
    @allure.title('Смена блока "Оптимальный/Быстрый"')
    def test_show_route_block_switch(self, driver):
        route_page = RoutePage(driver)
        route_page.enter_route(data.address_a, data.address_b)

        assert route_page.is_visible(locators.rate_block_results)

        # Check initial state - Быстрый should be active
        assert route_page.is_element_active(locators.rate_type_fast)
        assert not route_page.is_element_active(locators.rate_type_opt)

        route_page.click_element(locators.rate_type_opt)
        plan_a = route_page.get_text(locators.rate_block_results)
        
        # Check that Оптимальный is now active
        assert route_page.is_element_active(locators.rate_type_opt)
        assert not route_page.is_element_active(locators.rate_type_fast)

        route_page.click_element(locators.rate_type_fast)
        plan_b = route_page.get_text(locators.rate_block_results)
        
        # Check that Быстрый is active again
        assert route_page.is_element_active(locators.rate_type_fast)
        assert not route_page.is_element_active(locators.rate_type_opt)

        assert plan_a != plan_b


    @allure.title('Проверка блока "Свой"')
    def test_show_route_block_own(self, driver):
        route_page = RoutePage(driver)
        route_page.enter_route(data.address_a, data.address_b)

        assert route_page.is_visible(locators.rate_block_results)

        route_page.click_element(locators.rate_type_own)
        assert route_page.is_element_active(locators.rate_type_own)

        transfer_type_elements = route_page.find_elements(locators.transfer_types)
        for transfer_type in transfer_type_elements:
            assert route_page.is_clickable(transfer_type)


    @allure.title('Кнопка "Заказать такси"')
    def test_show_route_block_order_button(self, driver):
        route_page = RoutePage(driver)
        route_page.enter_route(data.address_a, data.address_b)

        route_page.click_element(locators.rate_type_fast)

        assert route_page.is_clickable(locators.taxi_button)


    @allure.title('Кнопка "Забронировать"')
    def test_show_route_block_book_button(self, driver):
        route_page = RoutePage(driver)
        route_page.enter_route(data.address_a, data.address_b)

        route_page.click_element(locators.rate_type_own)
        route_page.click_element(locators.type_drive)

        assert route_page.is_clickable(locators.book_button)


    @allure.title('Проверяем тарифы такси')
    def test_show_route_block_taxi_rates(self, driver):
        route_page = RoutePage(driver)
        route_page.enter_route(data.address_a, data.address_b)

        route_page.click_element(locators.rate_type_fast)
        route_page.is_clickable(locators.taxi_button)
        route_page.click_element(locators.taxi_button)
        
        tariff_cards = route_page.find_elements(locators.taxi_rate_cards)
        assert len(tariff_cards) == 6, f"Expected 6 tariff cards, but found {len(tariff_cards)}"

        # Проверяем, что все тарифы присутствуют по ТЗ
        tariff_card_titles = []
        for card in tariff_cards:
            title_element = card.find_element(*locators.tcard_title)
            route_page.is_visible(locators.tcard_title)
            tariff_card_titles.append(title_element.text)
        
        for rate_name in data.plan_list:
            assert rate_name in tariff_card_titles, f"Rate name '{rate_name}' not found in tariff card titles. Found: {tariff_card_titles}"
        
        active_tariff_cards = route_page.find_elements(locators.taxi_rate_active)
        assert len(active_tariff_cards) == 1, f"Expected 1 active tariff card, but found {len(active_tariff_cards)}"
        
        assert route_page.is_element_active(locators.taxi_rate_active), "Active tariff card should have 'active' class"


    @allure.title('Проверяем информацию о тарифах такси')
    def test_show_route_block_taxi_rates_info(self, driver):
        route_page = RoutePage(driver)
        route_page.enter_route(data.address_a, data.address_b)

        route_page.click_element(locators.rate_type_fast)
        route_page.is_clickable(locators.taxi_button)
        route_page.click_element(locators.taxi_button)
        
        tariff_cards = route_page.find_elements(locators.taxi_rate_cards)
        assert len(tariff_cards) == 6, f"Expected 6 tariff cards, but found {len(tariff_cards)}"
        
        route_page.hover_element(locators.i_button)
        assert route_page.is_visible(locators.rate_description)

        rate_title_text = route_page.get_text(locators.rate_title)
        rate_description_text = route_page.get_text(locators.rate_description)
        
        assert rate_title_text in data.rate_description_dict, f"Rate title '{rate_title_text}' not found in rate_description_dict"
        
        expected_description = data.rate_description_dict[rate_title_text]
        assert rate_description_text == expected_description, f"Description mismatch for '{rate_title_text}'. Expected: '{expected_description}', Got: '{rate_description_text}'"

        route_page.scroll_to_element(locators.form_comment, timeout=5)
        assert route_page.check_form_order()


    @allure.title("Вызов такси - проверка цены")
    def test_taxi_order_match_price(self, driver):
        route_page = RoutePage(driver)
        
        route_page.fill_field(locators.field_from, data.address_a)
        route_page.fill_field(locators.field_to, data.address_b)

        route_page.click_element(locators.rate_type_fast)
        route_page.click_element(locators.taxi_button)

        route_page.scroll_to_element(locators.rate_req)
        route_page.click_element(locators.rate_req)
        route_page.click_element(locators.laptop_switch)
        
        route_page.click_element(locators.order_button)

        assert route_page.check_order_window()

        route_page.setTimeout(route_page.get_order_timer_value())
        assert route_page.check_waiting_window()
        
        route_page.click_element(locators.block_button_details)
        
        route_page.is_visible(locators.order_details_block, timeout=10)
        
        price_value = route_page.get_tcard_price_value()
        order_details_text = route_page.get_text(locators.order_details_block)
        assert price_value in order_details_text, f"Price '{price_value}' not found in order details"

    
    @allure.title("Вызов такси - отмена")
    @pytest.mark.xfail(reason='Кнопка "Отмена" не работает')
    def test_taxi_order_cancel(self, driver):
        route_page = RoutePage(driver)
        
        route_page.fill_field(locators.field_from, data.address_a)
        route_page.fill_field(locators.field_to, data.address_b)

        route_page.click_element(locators.rate_type_fast)
        route_page.click_element(locators.taxi_button)

        route_page.scroll_to_element(locators.rate_req)
        route_page.click_element(locators.rate_req)
        route_page.click_element(locators.laptop_switch)
        
        route_page.click_element(locators.order_button)

        assert route_page.check_order_window()

        route_page.setTimeout(route_page.get_order_timer_value())
        assert route_page.check_waiting_window()
        
        route_page.click_element(locators.block_button_cancel)

        assert not route_page.is_visible(locators.taxi_waiting)

        