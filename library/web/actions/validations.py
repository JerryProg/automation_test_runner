import logging
import time
import sys

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common import exceptions as SE
from selenium.webdriver.common.keys import Keys


class WebValidations:
    def __init__(self, web_driver):
        self.web_driver = web_driver


    def locate_element(self, e_locator):
        try:
            element = WebDriverWait(self.web_driver, 5).until(EC.presence_of_element_located(e_locator))
            
            if element:
                ActionChains(self.web_driver).move_to_element(element).perform()
                time.sleep(0.5)
                return element
            
        except SE.TimeoutException as e:
            logging.error('No se encontro el elemento, verificarlo en la prueba')


    def validate_element(self, e_locator):
        try:
            element = WebDriverWait(self.web_driver, 5).until(EC.presence_of_element_located(e_locator))
            
            if element:
                ActionChains(self.web_driver).move_to_element(element).perform()
                time.sleep(0.5)
                return True
                        
        except Exception as e:
            logging.error('No se encontro el elemento, verificarlo en la prueba')


    def text_in_element(self, element):
        pass

    def send_esc_key(self, e_locator):
        try:
            element = WebDriverWait(self.web_driver, 5).until(EC.presence_of_element_located(e_locator))
            
            if element:
                ActionChains(self.web_driver).send_keys(Keys.ESCAPE).perform()
                time.sleep(0.5)
                return True
                        
        except Exception as e:
            logging.error('No se encontro el elemento, verificarlo en la prueba')        

