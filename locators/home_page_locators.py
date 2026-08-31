from selenium.webdriver.common.by import By


class HomePageLocators:

    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']/..")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']/..")
    FLUO_BUN_IMAGE = (By.XPATH, "//a[contains(@class, 'Burger')]//p[text()='Флюоресцентная булка R2-D3']/..")
    BUNS_INFO_POPUP_TEXT = (By.XPATH, "//h2[text()='Детали ингредиента']")
    BUNS_INFO_POPUP_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'modal__close')]")
    ORDER_CONSTRUCTOR = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor')]")
    POPUP = (By.XPATH, "//div[@class='Modal_modal__contentBox__sCy8X pt-10 pb-15']/../..")
    INGREDIENT_COUNTER = (By.XPATH, "//ul[1]/a[1]//p[@class='counter_counter__num__3nue1']")
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_POPUP_CLOSE_BUTTON = (By.XPATH,"//section[.//p[contains(text(), 'идентификатор заказа')]]//button[contains(@class, 'Modal_modal__close')]")
    ORDER_POPUP_ID_ORDER = (By.XPATH, "//p[contains(text(), 'идентификатор заказа')]/../h2")
    MODAL_OVERLAY = (By.CSS_SELECTOR, ".Modal_modal_overlay__x2ZCr")