
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Chrome(options=options)
    browser.get("http://localhost:8000")

    yield browser

    browser.quit()


# Тест 1. Проверка заголовка страницы
def test_page_title(driver):
    assert driver.title == "Регистрация пользователя"


# Тест 2. Проверка наличия полей формы
def test_form_fields(driver):
    assert driver.find_element(By.ID, "username").is_displayed()
    assert driver.find_element(By.ID, "email").is_displayed()
    assert driver.find_element(By.ID, "password").is_displayed()


# Тест 3. Проверка обязательности заполнения полей
def test_required_fields(driver):
    form = driver.find_element(By.ID, "registrationForm")

    is_valid = driver.execute_script(
        "return arguments[0].checkValidity();", form
    )

    assert is_valid is False


# Тест 4. Проверка успешной регистрации
def test_successful_registration(driver):
    driver.find_element(By.ID, "username").send_keys("TestUser")
    driver.find_element(By.ID, "email").send_keys("test@example.com")
    driver.find_element(By.ID, "password").send_keys("123456")

    driver.find_element(By.ID, "submitButton").click()

    message = WebDriverWait(driver, 5).until(
        lambda d: d.find_element(By.ID, "message").text
    )

    assert message == "Регистрация успешно завершена!"
