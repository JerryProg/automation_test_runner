import os
import re
import json
import time

from pathlib import Path
from datetime import datetime
from collections import namedtuple

from library.utils.global_var import GlobalVars
from library.utils.finder import Finder
from library.utils.data_classes import (TestInfo, TestTempData, TestResult)


class TestResources:
    def create_evidence_resources(self, test_name):
        '''
        Create a temp file with needed test paths information and the dirs
        '''
        # Test date
        td = datetime.now().strftime('%d-%m-%Y_%H-%M-%S')

        temp_data = {}

        if test_name.endswith('.py'):
            test_name.replace('.py', '')

        # Create logs dir if doesn't exists
        log_path = os.path.join(GlobalVars.LOG_DIR.value, '{}.txt'.format(test_name))
        Path(GlobalVars.LOG_DIR.value).mkdir(parents=True, exist_ok=True)            
        
        # Create temp data file and its dir
        temp_data_path = os.path.join(GlobalVars.TEMP_DATA_DIR.value, '{}.json'.format(test_name))
        Path(GlobalVars.TEMP_DATA_DIR.value).mkdir(parents=True, exist_ok=True)

        # Create evidence dir if doesn't exists
        evidence_path = os.path.join(GlobalVars.EVIDENCE_DIR.value, '{}_{}'.format(test_name, td))
        Path(evidence_path).mkdir(parents=True, exist_ok=True)

        # Create result dir and file
        result_path = os.path.join(GlobalVars.RESULTS_DIR.value, '{}_{}.json'.format(test_name, td))
        Path(GlobalVars.RESULTS_DIR.value).mkdir(parents=True, exist_ok=True)

        # Create doc evidence dirs for html and pdf result files
        Path(GlobalVars.HTML_DOCS_DIR.value).mkdir(parents=True, exist_ok=True)
        # Path(GlobalVars.PDF_DOCS_DIR.value).mkdir(parents=True, exist_ok=True)
        
        temp_data = TestTempData(log_path=log_path,
                                 evidence_path=evidence_path,
                                 result_path=result_path,
                                 test_start_date=td)

        # Create result file
        with open(temp_data_path, 'w') as f:
            json.dump(temp_data._asdict(), f, indent=4)

    
    def read_test_data(self, test_name, file_path):
        test_data = {}
        test_file = '{}.json'.format(test_name)

        test_path = Finder().file_finder(test_file, file_path)

        # Get the url and browser
        with open(test_path) as f:
            first_data = json.load(f)
            test_data = first_data
            # print(first_data)

        return test_data
    

    def read_log_file(self, test_name):
        log_file_path = os.path.join(GlobalVars.LOG_DIR.value, '{}.txt'.format(test_name))
        lg_file = Path(log_file_path)

        if lg_file.is_file():          
            test_status = []
            tc_errors = []

            with open(log_file_path, 'r') as lf:
                for line in lf:
                    # Get the test case failed
                    if re.match('FAIL:', line):
                        error_item = line.split()[1]
                        # test_case_error = error_item
                        # print('test_case_error', error_item)

                    if re.match('ERROR:', line):
                        error_item = line.split()[1]
                        # tc_errors.insert(0, error_item)
                        # print('test_case_error', error_item)                        

                    # Verify if error is from a assertion
                    if re.search(r'(?=\w)Error:', line):
                        tc_errors = line.split(':')
                        tc_errors.insert(0, error_item)
                        # print('Error en ', tc_errors)
                    
                    # Get the execution succeed time
                    if 'Ran' in line:
                        test_perf_time = line.split()[-1]

                    # Verify the test status
                    if re.match('FAILED', line):
                        test_status.append(line)
                        # print(test_status)

                                    
            TestResults = namedtuple('TestResults', ['test_status', 'test_errors', 'test_perform_time'], 
                                     defaults=['ok', 'no errors', test_perf_time])
            ts = TestResults()
            # print('test results: ', ts)
            
            if test_status:
                ts_failed = ts._replace(test_status='failed', test_errors=' '.join(tc_errors))
                
                # print('test status failed: ', ts_failed)
                
                return ts_failed._asdict()
            
            return ts._asdict()
        

    def get_test_steps_format(self, test_name):
        test_steps = []
        test_info = self.read_test_data(test_name, GlobalVars.TEST_APPROACH_DIR.value)

        for item in test_info['test_steps']:
            step_format = 'Action: {}\nResult: {}'.format(item['action'], item['result'] )
            test_steps.append(step_format)
        
        return test_steps
    

    def create_test_result(self, test_name, partial_res):
        '''
        Crea el archivo con los resultados de la prueba realizada
        '''
        # Read the primary test info
        primary_test_data = TestResources().read_test_data(test_name, GlobalVars.TEST_APPROACH_DIR.value)
        temp_test_data = TestResources().read_test_data(test_name, GlobalVars.TEMP_DATA_DIR.value)

        test_result_file = os.path.join(GlobalVars.RESULTS_DIR.value, '{}_{}.json'.format(test_name, temp_test_data['test_start_date']))

        # Create the final result data
        test_result = TestResult(test_perform_date=temp_test_data['test_start_date'],
                                 test_duration_time=partial_res['test_perform_time'],
                                 test_result=partial_res['test_status'],
                                 test_errors=partial_res['test_errors'])


        with open(test_result_file, 'w') as tfr:
            json.dump(test_result._asdict(), tfr, indent=4)    


    def create_test_script():
        '''
        Se crea el archivo con el nombre de la prueba la cual contiene la estructura inicial para desarrollar
        la prueba, puede ser con el enfoque tdd o bdd
        '''
        pass


    def download_test_information(self, test_name):
        '''
        Se descargan los datos de la prueba y se almacenan en el proyecto como archivos json con el nombre de la prueba
        en las carpetas test_approach y test_info.
        '''
        # Downloaded test info from api here
        test_temp_from_api_info = TestResources().read_test_data(test_name, GlobalVars.TEST_APPROACH_DIR.value)

        
        # insert the info in nametuple
        test_information = TestInfo(test_id=test_temp_from_api_info['test_id'],
                                    test_name=test_temp_from_api_info['test_name'],
                                    test_creation_date=test_temp_from_api_info['test_creation_date'],
                                    test_device=test_temp_from_api_info['test_device'],
                                    test_os=test_temp_from_api_info['test_os'],
                                    test_app=test_temp_from_api_info['test_app'],
                                    test_web_url=test_temp_from_api_info['test_web_url'],
                                    test_web_browser=test_temp_from_api_info['test_web_browser'],
                                    test_steps=test_temp_from_api_info['test_steps'])
        
        return test_information._asdict()