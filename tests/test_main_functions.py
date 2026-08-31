from pages.home_page import HomePage
from pages.order_feed_page import OrderFeedPage
import allure


@allure.feature("Основной функционал")
class TestMainFunctions:

    @allure.title("Переход по кнопке 'Конструктор'")
    @allure.description("Проверка перехода на главную страницу по клику на кнопку 'Конструктор'")
    def test_transition_to_constructor(self, driver):

        home_page = HomePage(driver)
        home_page.open()
        home_page.click_on_order_feed_button()
        order_page = OrderFeedPage(driver)
        order_page.click_on_constructor_button()
        
        assert home_page.get_url() == HomePage.URL


    @allure.title("Переход по кнопке 'Лента заказов'")
    @allure.description("Проверка перехода на страницу ленты заказов по клику на кнопку 'Лента заказов'")
    def test_transition_to_order_feed(self, driver):
    
        home_page = HomePage(driver)
        home_page.open()
        home_page.click_on_order_feed_button()
        order_page = OrderFeedPage(driver)
    
        assert 'feed' in order_page.get_url()


    @allure.title("Открытие попапа информации об ингредиенте'")
    @allure.description("Проверка открытия попапа с информацией об ингредиенте по клику на ингредиенте")
    def test_open_ingredient_info(self, driver):

        home_page = HomePage(driver)
        home_page.open()
        home_page.click_on_constructor_ingredient()

        assert 'opened' in home_page.get_popup_attribute()
        assert 'Детали ингредиента' in home_page.check_ingredient_info_popup()  


    @allure.title("Закрытие попапа информации об ингредиенте' по кнопке 'X'")
    @allure.description("Проверка закрытия попапа с информацией об ингредиенте по клику на кнопку закрытия попапа")
    def test_close_ingredient_info_popup_by_close_button(self, driver):

        home_page = HomePage(driver)
        home_page.open()
        home_page.click_on_constructor_ingredient()
        home_page.click_on_popup_close_button()

        assert 'opened' not in home_page.get_popup_attribute()


    @allure.title("Увеличение счетчика ингредиента")
    @allure.description("Проверка увеличения счетчика ингредиента при его добавлении в конструктор")
    def test_change_ingredient_counter(self, driver):

        home_page = HomePage(driver)
        home_page.open()
        home_page.move_ingredient_to_constructor()

        assert home_page.check_ingredient_counter() == '2'
