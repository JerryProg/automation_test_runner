import time

from appium import webdriver
from appium.options.android import UiAutomator2Options

from library.utils.resources import TestResources
from library.utils.global_var import GlobalVars

class MobileConfig:
    def device_config(self, test_name):
        '''
        Se configura los datos necesarios para inicilaizar la prueba; url y capabilities
        '''
        test_mobile_data = TestResources().read_test_data(test_name, GlobalVars.TEST_MOBILE_INFO_DIR.value)
        
        mobile_driver = webdriver.Remote(test_mobile_data['test_appium_url'],
                              options=UiAutomator2Options().load_capabilities(test_mobile_data['capabilities']))
        
        return mobile_driver
        

        
