import time

from selenium import webdriver
from decouple import config


class Browser:
    def __init__(self, browser):
        self.browser = browser        

    def browser_config(self):
        if self.browser == 'chrome':
            chrome_options = webdriver.ChromeOptions()
            chrome_options.add_argument('--start-maximized')
            wd = webdriver.Chrome(options=chrome_options)
            # wd.get(test_url)
        if self.browser == 'firefox':
            wd = webdriver.Firefox()
            # wd.get(test_url)

        time.sleep(1)
        
        return wd
    

# if __name__ == '__main__':
#     wd_test = Browser
#     wd_test.choose_browser('chrome')
