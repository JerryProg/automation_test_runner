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
    def outline_element_on(wd, element):
        wd.execute_script('return arguments[0].style.outline', element)
        wd.execute_script("arguments[0].style.outline = '#0f0 solid 3px'", element)
        time.sleep(0.5)

    def outline_element_off(wd, element):
        outline_element = wd.execute_script('return arguments[0].style.outline', element)
        wd.execute_script("arguments[0].style.outline = arguments[1];", element, outline_element)
        
        # wd.execute_script('return arguments[0].style.outline', element)
        # wd.execute_script("arguments[0].style.outline = '#000 solid 3px'", element)
        time.sleep(0.5)

    def take_evidence(wd, evidence_path, img_name):
        evidence_full_path = os.path.join(evidence_path, '{}.png'.format(img_name))
        wd.save_screenshot(evidence_full_path)
        time.sleep(0.5)



