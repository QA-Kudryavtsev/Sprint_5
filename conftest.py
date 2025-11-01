import pytest
import random
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.fixture
def random_email():
    number = random.randint(10000, 99999)
    return f"user{number}@google.com"
