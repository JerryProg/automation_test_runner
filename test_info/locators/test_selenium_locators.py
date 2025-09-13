from enum import Enum

from selenium.webdriver.common.by import By


class TestSeleniumLocators(Enum):
    '''
    Elements of test url
    '''
    WEB_BODY = (By.XPATH, '/html/body')
    FORM_BUTTON = (By.XPATH, '/html/body/div/div/li[14]/a')
    FIRST_NAME = (By.XPATH, '//*[@id="first-name"]')
    LAST_NAME = (By.XPATH, '//*[@id="last-name"]')
    JOB_TITLE = (By.XPATH, '//*[@id="job-title"]')
    HIGH_SCHOOL_EDUCATION = (By.XPATH, '//*[@id="radio-button-1"]')
    COLLEGE_EDUCATION = (By.XPATH, '//*[@id="radio-button-2"]')
    GRAD_SCHOOL_EDUCATION = (By.XPATH, '//*[@id="radio-button-3"]')
    MALE_GENDER = (By.XPATH, '//*[@id="checkbox-1"]')
    FEMALE_GENDER = (By.XPATH, '//*[@id="checkbox-2"]')
    OTHER_GENDER = (By.XPATH, '//*[@id="checkbox-3"]')
    YEARS_EXPERIENCE = (By.XPATH, '//*[@id="select-menu"]')
    DATE = (By.XPATH, '//*[@id="datepicker"]')
    SUBMIT_BUTTON = (By.XPATH, '/html/body/div/form/div/div[8]/a')
    SUCCEED_ALERT =  (By.XPATH, '/html/body/div/div')
    MAIN_TITLE_WEB = (By.XPATH, '/html/body/div/div/h1')

    
