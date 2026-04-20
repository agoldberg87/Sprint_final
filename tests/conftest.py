import pytest
from selenium import webdriver

@pytest.fixture
def driver():

    driver = webdriver.Chrome()
    driver.get("https://ez-route.stand.praktikum-services.ru/")
    yield driver

    driver.quit()