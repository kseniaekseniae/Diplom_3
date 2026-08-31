from selenium.webdriver.common.by import By


class GeneralLocators:

    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']/..")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']/..")