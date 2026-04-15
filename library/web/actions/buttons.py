import logging
import time
import sys

from selenium.webdriver.support.select import Select
from selenium.common import exceptions as SE

from library.web.actions.validations import WebValidations


class WebButton:
    def __init__(self, web_driver):
        self.web_driver = web_driver

    def click_button(self, locator):
        try:
            btn = WebValidations(self.web_driver).locate_element(locator)           
            btn.click()
            time.sleep(0.5)
        
        except SE.NoSuchElementException as e:
            logging.error(e)
            