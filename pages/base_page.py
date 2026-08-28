import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver


    @allure.step("Открываем страницу")
    def open(self):
        self.driver.get(self.URL)


    @allure.step("Получаем URL страницы")
    def get_url(self):
        return self.driver.current_url


    @allure.step("Ожидаем видимость элемента: {locator}")
    def _wait_for_element_visible(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))


    @allure.step("Ожидаем кликабельность элемента: {locator}")
    def _wait_for_element_clickable(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))  


    @allure.step("Кликаем по элементу: {locator}")
    def click_on_element(self, locator):
        self._wait_for_element_visible(locator)
        self._wait_for_element_clickable(locator).click()


    @allure.step("Получаем текст из элемента: {locator}")
    def get_text_from_element(self, locator):
        return self._wait_for_element_visible(locator).text


    @allure.step("Получаем значение атрибута элемента: {locator}")
    def get_attribute(self, locator, attrubute):
        return self._wait_for_element_visible(locator).get_attribute(attrubute)

    
    @allure.step("Перемещаем элемент из одного место в другое:")
    def drag_and_drop_js(self, source_element, target_element):

        js_script = """
        function createEvent(typeOfEvent) {
        var event = document.createEvent("CustomEvent");
        event.initCustomEvent(typeOfEvent, true, true, null);
        event.dataTransfer = {
            data: {},
            setData: function (key, value) { this.data[key] = value; },
            getData: function (key) { return this.data[key]; }
        };
        return event;
        }
        function dispatchEvent(element, event, transferData) {
        if (transferData !== undefined) { event.dataTransfer = transferData; }
        if (element.dispatchEvent) { element.dispatchEvent(event); }
        else if (element.fireEvent) { element.fireEvent("on" + event.type, event); }
        }
        function simulateHTML5DragAndDrop(element, target) {
        var dragStartEvent = createEvent('dragstart');
        dispatchEvent(element, dragStartEvent);
        var dropEvent = createEvent('drop');
        dispatchEvent(target, dropEvent, dragStartEvent.dataTransfer);
        var dragEndEvent = createEvent('dragend');
        dispatchEvent(element, dragEndEvent, dragStartEvent.dataTransfer);
        }
        simulateHTML5DragAndDrop(arguments[0], arguments[1]);"""

        self.driver.execute_script(js_script, source_element, target_element)


    @allure.step("Записываем токены в localStorage браузера и перезагружаем страницу")
    def authorize_via_local_storage(self, access_token, refresh_token):
        self.driver.execute_script(f"window.localStorage.setItem('accessToken', '{access_token}');")
        self.driver.execute_script(f"window.localStorage.setItem('refreshToken', '{refresh_token}');")
        self.driver.refresh()


    @allure.step("Выполняем js-клик по элементу")
    def js_click(self, button):
        self.driver.execute_script("arguments[0].click();",button)
     

    @allure.step("Ждем, пока текст элемента перестанет быть определенным значением")
    def _wait_for_text_not_equal(self, locator, text):

        def check_text(driver):
            return driver.find_element(*locator).text != text

        WebDriverWait(self.driver, 10).until(check_text) 


    @allure.step("Ждем, пока оверлеи загрузки скроются")
    def wait_for_modal_overlay_hidden(self, locator):

        def check_overlay(driver):
            overlays = driver.find_elements(*locator)

            for overlay in overlays:
                if overlay.value_of_css_property("visibility") != "hidden":
                    return False

            return True

        WebDriverWait(self.driver, 10).until(check_overlay)      