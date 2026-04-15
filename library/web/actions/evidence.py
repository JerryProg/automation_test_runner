import logging
import time
import os

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common import exceptions as SE

from library.utils.global_var import GlobalVars


class WebEvidence:
    def __init__(self, web_driver):
        self.web_driver = web_driver


    def outline_element_on(self, element):
        element_without_style = self.web_driver.execute_script('return arguments[0].style.outline', element)
        self.web_driver.execute_script("arguments[0].style.outline = '#0f0 solid 3px'", element)
        time.sleep(0.5)
        return element_without_style

    def outline_element_off(self, element, prev_elem):
        self.web_driver.execute_script("arguments[0].style.outline = arguments[1];", element, prev_elem)
        time.sleep(0.5)

    def take_evidence(self, evidence_path, img_name):
        evidence_full_path = os.path.join(evidence_path, '{}.png'.format(img_name))
        self.web_driver.save_screenshot(evidence_full_path)
        time.sleep(0.5)



