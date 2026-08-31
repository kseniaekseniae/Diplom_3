import pytest
import allure
from pages.home_page import HomePage
from pages.order_feed_page import OrderFeedPage
from locators.order_feed_locators import OrderFeedLocators


@allure.feature("Раздел 'Лента заказов'")
class TestOrderFeedSection:

    @allure.title("Увеличение значения счетчика выполненных заказов")
    @allure.description("Проверка увеличения счетчика выполненных заказов в ленте заказов при оформлении заказа")
    @pytest.mark.parametrize('counter', [OrderFeedLocators.TODAY_PERFOMED_ORDER_COUNTER, OrderFeedLocators.ALL_TIME_PERFOMED_ORDER_COUNTER])
    def test_increase_perfomed_orders_counter(self, driver, registered_user, counter):

        home_page = HomePage(driver)
        home_page.open()
        home_page.authorize_user(registered_user["accessToken"], registered_user["refreshToken"])
        home_page.click_on_order_feed_button()
        order_page = OrderFeedPage(driver)
        last_value = order_page.get_perfomed_order_counter_value(counter)
        order_page.click_on_constructor_button()
        home_page.move_ingredient_to_constructor()
        home_page.click_on_create_order_button()
        home_page.click_on_order_popup_close_button()
        home_page.click_on_order_feed_button()
        current_value = order_page.get_perfomed_order_counter_value(counter)

        assert current_value > last_value


    @allure.title("Появление номера заказа в разделе 'В работе'")
    @allure.description("Проверка появления номера оформленного заказа в разделе 'В работе' ленты заказов")
    def test_appear_order_in_order_feed(self, driver, registered_user):

        home_page = HomePage(driver)
        home_page.open()
        home_page.authorize_user(registered_user["accessToken"], registered_user["refreshToken"])
        home_page.move_ingredient_to_constructor()
        home_page.click_on_create_order_button()
        order_number = home_page.wait_for_order_number()
        home_page.click_on_order_popup_close_button()
        home_page.click_on_order_feed_button()
        order_page = OrderFeedPage(driver)

        assert order_number in order_page.check_order_in_work()