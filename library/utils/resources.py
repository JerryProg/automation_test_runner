import os
import re
import json
import time

from pathlib import Path
from datetime import datetime

from library.utils.global_var import GlobalVars
from library.utils.finder import Finder


class WebResources:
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
        
        
        temp_data = {
            "log_path" : log_path,
            "evidence_path" : evidence_path,
            "result_path" : result_path,
            "test_start_date" : td
        }

        # Create result file
        with open(temp_data_path, 'w') as f:
            json.dump(temp_data, f, indent=4)

    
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
            test_case_error = ''
            ts = {}
            tc_error = []
            with open(log_file_path, 'r') as lf:
                for line in lf:
                    if 'ERROR' in line:
                        error_item = lf.readline()
                        tc_error.append(error_item)
                        # print(tc_error)
                    if 'ERROR:' in line:
                        test_case_error = line.split()[1]
                        # print('Error en ', test_case_error)
                    elif 'Ran' in line:
                        test_perform_time = line.split()[-1]
            
            if test_case_error:
                ts = {
                    "test_status" : "failed",
                    "test_errors" : [test_case_error, tc_error[0][:-1]],
                    "test_perform_time" : test_perform_time
                }
            else:
                ts = {
                    "test_status" : "ok",
                    "test_errors" : "no errors",
                    "test_perform_time" : test_perform_time
                }
        
            return ts
        
    def get_test_steps_format(self, test_name):
        test_steps = []
        test_info = self.read_test_data(test_name, GlobalVars.TEST_APPROACH_DIR.value)

        for item in test_info['test_steps']:
            step_format = 'Action: {}\nResult: {}'.format(item['action'], item['result'] )
            test_steps.append(step_format)
        
        return test_steps
