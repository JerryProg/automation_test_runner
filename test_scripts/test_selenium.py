import unittest
import logging

from pathlib import Path

from library.web.browser import Browser
from library.web.actions.buttons import WebButton
from library.web.actions.validations import WebValidations
from library.web.actions.evidence import WebEvidence
from library.web.actions.select import WebSelect

from library.utils.resources import WebResources
from library.utils.global_var import GlobalVars
from test_info.locators.test_selenium_locators import TestSeleniumLocators as Locators


class TestSelenium(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Initial logging
        logging.basicConfig(format='%(levelname)s %(asctime)s\n%(message)s', level=logging.INFO)

        # Initial settings
        cls.test_name = Path(__file__).stem
        cls.test_info = WebResources().read_test_data(cls.test_name, GlobalVars.TEST_APPROACH_DIR.value)
        cls.test_data = WebResources().read_test_data(cls.test_name, GlobalVars.TEST_DATA_DIR.value) 
        cls.evidence_path = WebResources().read_test_data(cls.test_name, GlobalVars.TEMP_DATA_DIR.value)
        cls.test_steps = WebResources().get_test_steps_format(cls.test_name)

        cls.wd = Browser(cls.test_info['test_browser']).browser_config()
        cls.buttons = WebButton

        logging.info('Test name: {}\nBrowser: {}\nUrl: {}'.format(cls.test_name, cls.test_info['test_browser'], cls.test_info['test_url']))

    def test_case_01(self):
        # Acción: Abrir el navegador y ingresar en el sitio web.
        # Resultado: Se muestra la página de inicio del sitio web.

        logging.info(self.test_steps[0])

        self.wd.get(self.test_info['test_url'])

        # Validation
        main_title = WebValidations.validate_element(self.wd, Locators.MAIN_TITLE_WEB.value)
        self.assertTrue(main_title, 'No se encontro el elemento')

        # Action Evidence
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '1a_home_page')        
        
        # Validation
        validate_form = WebValidations.validate_element(self.wd, Locators.FORM_BUTTON.value)
        self.assertTrue(validate_form, 'No se encontro el elemento')

        # Result Evidence
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '1r_home_page')
     
    def test_case_02(self):
        # Acción: Dar click en el botón de formulario.
        # Resultado: Se muestra en formulario de registro.

        logging.info(self.test_steps[1])

        form_btn = WebValidations.locate_element(self.wd, Locators.FORM_BUTTON.value)

        # Action Evidence
        fb_init_style = WebEvidence.outline_element_on(self.wd, form_btn)
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '2a_form_button')
        WebEvidence.outline_element_off(self.wd, form_btn, fb_init_style)

        self.buttons.click_button(self, self.wd, Locators.FORM_BUTTON.value)

        # Validation
        validate_form_input = WebValidations.validate_element(self.wd, Locators.FIRST_NAME.value)
        self.assertTrue(validate_form_input, 'No se encontro el elemento')

        # Result Evidence
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '2r_form_first_name_input')

    def test_case_03(self):
        # Acción: Se muestran los campos en el formulario: first name, last name y job title.
        # Resultado: Se muestra los campos mencionados con la informacion del usuario.

        logging.info(self.test_steps[2])

        # Action Evidence
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '3a_form_name_job')

        # First name
        first_name_element = WebValidations.locate_element(self.wd, Locators.FIRST_NAME.value)
        fn_init_style = WebEvidence.outline_element_on(self.wd, first_name_element)
        first_name_element.send_keys(self.test_data['first_name'])

        # Last name
        last_name_element = WebValidations.locate_element(self.wd, Locators.LAST_NAME.value)
        ln_init_style = WebEvidence.outline_element_on(self.wd, last_name_element)
        last_name_element.send_keys(self.test_data['last_name'])

        # Job title
        job_title_element = WebValidations.locate_element(self.wd, Locators.JOB_TITLE.value)
        jt_init_style = WebEvidence.outline_element_on(self.wd, job_title_element)
        job_title_element.send_keys(self.test_data['job_title'])

        # Validation

        # Result Evidence
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '3r_form_name_job_fill')

        WebEvidence.outline_element_off(self.wd, first_name_element, fn_init_style)
        WebEvidence.outline_element_off(self.wd, last_name_element, ln_init_style)
        WebEvidence.outline_element_off(self.wd, job_title_element, jt_init_style)
        

    def test_case_04(self):
        # Acción: Se muestran los campos en el formulario: highest level of education y gender.
        # Resultado: Se muestra los campos mencionados con la informacion del usuario.
        
        logging.info(self.test_steps[3])

        # Action Evidence
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '4a_form_edu_gender')

        # Education checkbox
        edu_element = WebValidations.locate_element(self.wd, Locators.COLLEGE_EDUCATION.value)
        edu_init_style = WebEvidence.outline_element_on(self.wd, edu_element)

        edu_element.click()

        # Gender checkbox
        gen_element = WebValidations.locate_element(self.wd, Locators.MALE_GENDER.value)
        gen_init_style = WebEvidence.outline_element_on(self.wd, gen_element)

        gen_element.click()

        # Result Evidence
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '4r_form_edu_gender_fill')

        WebEvidence.outline_element_off(self.wd, edu_element, edu_init_style)
        WebEvidence.outline_element_off(self.wd, gen_element, gen_init_style)

    def test_case_05(self):
        # Acción: Se muestran los campos en el formulario: years of experience, date.
        # Resultado: Se muestra los campos mencionados con la informacion del usuario.

        logging.info(self.test_steps[4])

        date_elem = WebValidations.locate_element(self.wd, Locators.DATE.value)

        # Action Evidence
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '5a_form_exp_date')

        # Years of experience select
        yoe_element = WebValidations.locate_element(self.wd, Locators.YEARS_EXPERIENCE.value)
        yoe_init_style = WebEvidence.outline_element_on(self.wd, yoe_element)
        WebSelect.select_element(self, self.wd, Locators.YEARS_EXPERIENCE.value, self.test_data['experience'])

        # Date
        dat_init_style = WebEvidence.outline_element_on(self.wd, date_elem)
        date_elem.send_keys(self.test_data['date'])
        WebValidations.send_esc_key(self.wd, Locators.WEB_BODY.value)

        # Result Evidence
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '5r_form_exp_date_fill')

        WebEvidence.outline_element_off(self.wd, yoe_element, yoe_init_style)
        WebEvidence.outline_element_off(self.wd, date_elem, dat_init_style)        

    def test_case_06(self):
        # Acción: Se muestra en el formulario el boton submit y se da click.
        # Resultado: Se muestra la ventana de alerta de que los datos fueron ingresados correctamente.

        logging.info(self.test_steps[5])
        
        submit_btn = WebValidations.locate_element(self.wd, Locators.SUBMIT_BUTTON.value)
        sub_init_style = WebEvidence.outline_element_on(self.wd, submit_btn)

        # Action Evidence
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '6a_form_submit_btn')

        submit_btn.click()

        # Validation
        succeed_form = WebValidations.validate_element(self.wd, Locators.SUCCEED_ALERT.value)
        self.assertTrue(succeed_form, 'No se encontro el elemento')

        # Result Evidence
        WebEvidence.take_evidence(self.wd, self.evidence_path['evidence_path'], '6r_form_succeed_page')

        # Test result
        # logging.info('{}_STATUS_OK'.format(self.test_name))

    @classmethod
    def tearDownClass(cls):
        cls.wd.quit()