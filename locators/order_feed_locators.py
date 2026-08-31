from selenium.webdriver.common.by import By


class OrderFeedLocators:

    ALL_TIME_PERFOMED_ORDER_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/../p[contains(@class, 'OrderFeed')]")
    TODAY_PERFOMED_ORDER_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/../p[contains(@class, 'OrderFeed')]")
    ORDER_FEED_FORM = (By.XPATH, "//ul[@class='OrderFeed_list__OLh59']/li[1]//div/p")
    ORDER_IN_WORK = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]/li[contains(text(), '0')]")