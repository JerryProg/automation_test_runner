import unittest
import logging
import time

from pathlib import Path

from library.mobile.device_config import MobileConfig
from library.web.actions.buttons import WebButton
from library.web.actions.validations import WebValidations
from library.web.actions.evidence import WebEvidence
from library.web.actions.select import WebSelect

from library.utils.resources import TestResources
from library.utils.global_var import GlobalVars
from test_info.locators.test_mobile_android import TestMobileAndroidLocators as Locators


class TestMobileAndroid(unittest.TestCase):
    @classmethod    
    def setUpClass(cls):
        # Initial logging
        logging.basicConfig(format='%(levelname)s %(asctime)s\n%(message)s', level=logging.INFO)

        # Initial settings
        cls.test_name = Path(__file__).stem
        cls.test_info = TestResources().read_test_data(cls.test_name, GlobalVars.TEST_APPROACH_DIR.value)
        
        # cls.test_data = TestResources.read_test_data(cls.test_name, GlobalVars.TEST_DATA_DIR.value) 
        cls.evidence_path = TestResources().read_test_data(cls.test_name, GlobalVars.TEMP_DATA_DIR.value)
        cls.test_steps = TestResources().get_test_steps_format(cls.test_name)

        cls.md = MobileConfig().device_config(cls.test_name)

        # Automated actions
        cls.buttons = WebButton(cls.md)
        cls.validations = WebValidations(cls.md)
        cls.evidence = WebEvidence(cls.md)
        cls.select = WebSelect(cls.md)

        logging.info('Test name: {}\nBrowser: {}\nApp: {}\nVerificar que el server de Appium este activo'.format(cls.test_name, cls.test_info['test_device'], cls.test_info['test_app']))


    def test_case_01(self):
        # Acción: Selecionar la sección de propiedades.
        # Resultado: Se muestra la sección de propiedades.

        logging.info(self.test_steps[0])

        # Validation
        settings_app = self.validations.validate_element(Locators.CONEXIONES.value)
        self.assertTrue(settings_app, 'No se encontro el elemento')
        
        
        # # Action Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '1a_home_page')        
        
     
    def test_case_02(self):
        # Acción: Dar click en el botón de conexiones.
        # Resultado: Se muestran los tipos de conexiones disponibles en el dispositivo

        logging.info(self.test_steps[1])

        # conn_btn = self.validations.locate_element(Locators.CONEXIONES.value)

        self.buttons.click_button(Locators.CONEXIONES.value)


        # # Action Evidence
        self.evidence.take_evidence(self.evidence_path['evidence_path'], '2a_form_button')

        time.sleep(5)


    @classmethod
    def tearDownClass(cls):
        cls.md.quit()