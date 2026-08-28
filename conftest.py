import pytest
import requests
from selenium import webdriver
from helpers.generators import generate_user_data


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    elif request.param == "firefox":
        driver = webdriver.Firefox()
    yield driver
    driver.quit()


@pytest.fixture
def user_data():
    return generate_user_data()


@pytest.fixture
def registered_user(user_data):

    response = requests.post('https://stellarburgers.education-services.ru/api/auth/register', json=user_data)

    response = requests.post('https://stellarburgers.education-services.ru/api/auth/login', json=user_data)

    login_user_data = {"data": {"email":user_data["email"], "password":user_data["password"]}, "name": user_data["name"], "accessToken": response.json()["accessToken"], "refreshToken": response.json()["refreshToken"]}

    yield login_user_data

    if login_user_data["accessToken"]:

        response = requests.delete('https://stellarburgers.education-services.ru/api/auth/user', headers={'Authorization': login_user_data["accessToken"]})

        if response.status_code not in (200, 202, 204, 404):
            raise AssertionError(f'Не удалось удалить пользователя, код ошибки: {response.status_code}')