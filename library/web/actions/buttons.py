import logging
import time
import sys

from selenium.webdriver.support.select import Select
from selenium.common import exceptions as SE

from library.web.actions.validations import WebValidations


class WebButton:
    def click_button(self, wd, locator):
        try:
            btn = WebValidations.locate_element(wd, locator)           
            btn.click()
            time.sleep(0.5)
        
        except SE.NoSuchElementException as e:
            logging.error(e)
            