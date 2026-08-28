import allure
from locators.order_feed_locators import OrderFeedLocators
from locators.general_locators import GeneralLocators
from pages.base_page import BasePage


class OrderFeedPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Получаем значение счетчика выполненных заказов")
    def get_perfomed_order_counter_value(self, locator):
        return self.get_text_from_element(locator)


    @allure.step("Кликаем на кнопку 'Конструктор'")
    def click_on_constructor_button(self):
        from pages.home_page import HomePage
        self.click_on_element(GeneralLocators.CONSTRUCTOR_BUTTON)
        return HomePage(self.driver)


    @allure.step("Проверяем, что заказ появляется в разделе 'В работе' в ленте заказов")
    def check_order_in_work(self):
        return self.get_text_from_element(OrderFeedLocators.ORDER_IN_WORK)