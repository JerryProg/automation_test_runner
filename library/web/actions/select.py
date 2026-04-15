import logging
import time
import sys

from selenium.webdriver.support.select import Select
from selenium.common import exceptions as SE

from library.web.actions.validations import WebValidations


class WebSelect:
    def __init__(self, web_driver):
        self.web_driver = web_driver

    def select_element(self, locator, option_val):
        try:
            curr_elem = WebValidations(self.web_driver).locate_element(locator)           
            select = Select(curr_elem)
            select.select_by_visible_text(option_val)
        
        except SE.NoSuchElementException as e:
            logging.error(e)
            