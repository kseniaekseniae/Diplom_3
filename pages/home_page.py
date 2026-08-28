import allure
from locators.home_page_locators import HomePageLocators
from pages.base_page import BasePage


class HomePage(BasePage):

    URL = "https://stellarburgers.education-services.ru/"

    def __init__(self, driver):
        super().__init__(driver)


    @allure.step("Кликаем на кнопку 'Лента заказов'")
    def click_on_order_feed_button(self):
        from pages.order_feed_page import OrderFeedPage
        self.wait_for_modal_overlay_hidden(HomePageLocators.MODAL_OVERLAY)
        self.click_on_element(HomePageLocators.ORDER_FEED_BUTTON)
        return OrderFeedPage(self.driver)


    @allure.step("Кликаем на ингредиент")
    def click_on_constructor_ingredient(self):
        self.wait_for_modal_overlay_hidden(HomePageLocators.MODAL_OVERLAY)
        self.click_on_element(HomePageLocators.FLUO_BUN_IMAGE)


    @allure.step("Кликаем на кнопку закрытия попапа с информацией об ингредиенте")
    def click_on_popup_close_button(self):
        self.click_on_element(HomePageLocators.BUNS_INFO_POPUP_CLOSE_BUTTON)


    @allure.step("Проверяем текст на попапе с информацией об ингредиенте")
    def check_ingredient_info_popup(self):
        return self.get_text_from_element(HomePageLocators.BUNS_INFO_POPUP_TEXT)  


    @allure.step("Получаем значение атрибута 'class' попапа с информацией об ингредиенте")
    def get_popup_attribute(self):
        return self.get_attribute(HomePageLocators.POPUP, 'class')  


    @allure.step("Добавляем ингредиент в конструктор")
    def move_ingredient_to_constructor(self):
        ingredient = self._wait_for_element_visible(HomePageLocators.FLUO_BUN_IMAGE)
        constructor = self._wait_for_element_visible(HomePageLocators.ORDER_CONSTRUCTOR)
        self.drag_and_drop_js(ingredient, constructor)    


    @allure.step("Проверяем счетчик ингредиента")    
    def check_ingredient_counter(self):
        return self.get_text_from_element(HomePageLocators.INGREDIENT_COUNTER)


    @allure.step("Авторизуем пользователя") 
    def authorize_user(self, access_token, refresh_token):
        self.authorize_via_local_storage(access_token, refresh_token)


    @allure.step("Нажимаем на кнопку 'Оформить заказ'") 
    def click_on_create_order_button(self):
        self.wait_for_modal_overlay_hidden(HomePageLocators.MODAL_OVERLAY)
        self.click_on_element(HomePageLocators.CREATE_ORDER_BUTTON)


    @allure.step("Нажимаем на кнопку закрытия попапа заказа") 
    def click_on_order_popup_close_button(self):
        button = self._wait_for_element_visible(HomePageLocators.ORDER_POPUP_CLOSE_BUTTON)
        self.js_click(button)


    @allure.step("Ждем, пока не отобразится реальный номер заказа")
    def wait_for_order_number(self):
        self._wait_for_text_not_equal(HomePageLocators.ORDER_POPUP_ID_ORDER, "9999")
        return self.get_text_from_element(HomePageLocators.ORDER_POPUP_ID_ORDER)    
