import unittest
import logging

from pathlib import Path

from library.web.browser import Browser
from library.web.actions.buttons import WebButton
from library.web.actions.validations import WebValidations
from library.web.actions.evidence import WebEvidence
from library.web.actions.select import WebSelect

from library.utils.resources import TestResources
from library.utils.global_var import GlobalVars
from test_info.locators.test_selenium_locators import TestSeleniumLocators as Locators


class TestSelenium(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Initial logging configuration
        logging.basicConfig(format='%(levelname)s %(asctime)s\n%(message)s', level=logging.INFO)

        # Initial settings
        cls.test_name = Path(__file__).stem

        # Initial data for the test
        cls.test_info = TestResources().read_test_data(cls.test_name, GlobalVars.TEST_APPROACH_DIR.value)
        cls.test_data = TestResources().read_test_data(cls.test_name, GlobalVars.TEST_DATA_DIR.value) 
        
        cls.evidence_path = TestResources().read_test_data(cls.test_name, GlobalVars.TEMP_DATA_DIR.value)
        
        cls.test_steps = TestResources().get_test_steps_format(cls.test_name)

        cls.wd = Browser(cls.test_info['test_web_browser']).browser_config()

        # Automated actions
        cls.buttons = WebButton(cls.wd)
        cls.validations = WebValidations(cls.wd)
        cls.evidence = WebEvidence(cls.wd)
        cls.select = WebSelect(cls.wd)

        # Display initial info of the test
        logging.info('Test name: {}\nBrowser: {}\nUrl: {}'.format(cls.test_name, cls.test_info['test_web_browser'], cls.test_info['test_web_url']))

    def test_case_01(self):
        # Acción: Abrir el navegador y ingresar en el sitio web.
        # Resultado: Se muestra la página de inicio del sitio web.

        logging.info(self.test_steps[0])

        self.wd.get(self.test_info['test_web_url'])

        # Validation
        main_title = self.validations.validate_element(Locators.MAIN_TITLE_WEB.value)
        self.assertTrue(main_title, 'No se encontro el elemento')

        # Action Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '1a_home_page')        
        
        # Validation
        validate_form = self.validations.validate_element(Locators.FORM_BUTTON.value)
        self.assertTrue(validate_form, 'No se encontro el elemento')

        # Result Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '1r_home_page')
     
    def test_case_02(self):
        # Acción: Dar click en el botón de formulario.
        # Resultado: Se muestra en formulario de registro.

        logging.info(self.test_steps[1])

        form_btn = self.validations.locate_element(Locators.FORM_BUTTON.value)

        # Action Evidence
        fb_init_style = self.evidence.outline_element_on(form_btn)
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '2a_form_button')
        self.evidence.outline_element_off(form_btn, fb_init_style)

        self.buttons.click_button(Locators.FORM_BUTTON.value)

        # Validation
        validate_form_input = self.validations.validate_element(Locators.FIRST_NAME.value)
        self.assertTrue(validate_form_input, 'No se encontro el elemento')

        # Result Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '2r_form_first_name_input')

    def test_case_03(self):
        # Acción: Se muestran los campos en el formulario: first name, last name y job title.
        # Resultado: Se muestra los campos mencionados con la informacion del usuario.

        logging.info(self.test_steps[2])

        # Action Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '3a_form_name_job')

        # First name
        first_name_element = self.validations.locate_element(Locators.FIRST_NAME.value)
        fn_init_style = self.evidence.outline_element_on(first_name_element)
        first_name_element.send_keys(self.test_data['first_name'])

        # Last name
        last_name_element = self.validations.locate_element(Locators.LAST_NAME.value)
        ln_init_style = self.evidence.outline_element_on(last_name_element)
        last_name_element.send_keys(self.test_data['last_name'])

        # Job title
        job_title_element = self.validations.locate_element(Locators.JOB_TITLE.value)
        jt_init_style = self.evidence.outline_element_on(job_title_element)
        job_title_element.send_keys(self.test_data['job_title'])

        # Validation

        # Result Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '3r_form_name_job_fill')

        self.evidence.outline_element_off(first_name_element, fn_init_style)
        self.evidence.outline_element_off(last_name_element, ln_init_style)
        self.evidence.outline_element_off(job_title_element, jt_init_style)
        

    def test_case_04(self):
        # Acción: Se muestran los campos en el formulario: highest level of education y gender.
        # Resultado: Se muestra los campos mencionados con la informacion del usuario.
        
        logging.info(self.test_steps[3])

        # Action Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '4a_form_edu_gender')

        # Education checkbox
        edu_element = self.validations.locate_element(Locators.COLLEGE_EDUCATION.value)
        edu_init_style = self.evidence.outline_element_on(edu_element)

        edu_element.click()

        # Gender checkbox
        gen_element = self.validations.locate_element(Locators.MALE_GENDER.value)
        gen_init_style = self.evidence.outline_element_on(gen_element)

        gen_element.click()

        # Result Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '4r_form_edu_gender_fill')

        self.evidence.outline_element_off(edu_element, edu_init_style)
        self.evidence.outline_element_off(gen_element, gen_init_style)

    def test_case_05(self):
        # Acción: Se muestran los campos en el formulario: years of experience, date.
        # Resultado: Se muestra los campos mencionados con la informacion del usuario.

        logging.info(self.test_steps[4])

        date_elem = self.validations.locate_element(Locators.DATE.value)

        # Action Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '5a_form_exp_date')

        # Years of experience select
        yoe_element = self.validations.locate_element(Locators.YEARS_EXPERIENCE.value)
        yoe_init_style = self.evidence.outline_element_on(yoe_element)
        self.select.select_element(Locators.YEARS_EXPERIENCE.value, self.test_data['experience'])

        # Date
        dat_init_style = self.evidence.outline_element_on(date_elem)
        date_elem.send_keys(self.test_data['date'])
        self.validations.send_esc_key(Locators.WEB_BODY.value)

        # Result Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '5r_form_exp_date_fill')

        self.evidence.outline_element_off(yoe_element, yoe_init_style)
        self.evidence.outline_element_off(date_elem, dat_init_style)        

    def test_case_06(self):
        # Acción: Se muestra en el formulario el boton submit y se da click.
        # Resultado: Se muestra la ventana de alerta de que los datos fueron ingresados correctamente.

        logging.info(self.test_steps[5])
        
        submit_btn = self.validations.locate_element(Locators.SUBMIT_BUTTON.value)
        sub_init_style = self.evidence.outline_element_on(submit_btn)

        # Action Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '6a_form_submit_btn')

        submit_btn.click()

        # Validation
        succeed_form = self.validations.validate_element(Locators.SUCCEED_ALERT.value)
        self.assertTrue(succeed_form, 'No se encontro el elemento')

        # Result Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '6r_form_succeed_page')


    @classmethod
    def tearDownClass(cls):
        cls.wd.quit()