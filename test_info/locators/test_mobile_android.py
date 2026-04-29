from enum import Enum

from appium.webdriver.common.appiumby import AppiumBy


class TestMobileAndroidLocators(Enum):
    '''
    Elements of test url
    '''
    CONEXIONES = (AppiumBy.XPATH, '//*[@text="Conexiones"]')


    
