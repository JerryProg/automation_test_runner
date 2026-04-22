import subprocess
import shlex
import sys
import os
import json

from pathlib import Path

from library.utils.resources import WebResources
from library.utils.global_var import GlobalVars
from library.utils.documentation import Documentation
from library.utils.data_classes import TestResult

class Tester:
    def run_test(self, test_paths):
        '''
        Función que crea el comando para ejecutar la prueba con unittest
        '''
        for t_path in test_paths:
            at = t_path.split('/')
            
            # Get the test name            
            test_name = at[-1]

            if test_name.endswith('.py'):
                test_name = test_name.replace('.py', '')

            WebResources().create_evidence_resources(test_name)

            test_data = WebResources().read_test_data(test_name, GlobalVars.TEMP_DATA_DIR.value)
            # print('Test temp data:', test_data)

            run_test_command = 'python -m unittest -v -f {}'.format(t_path)
            
            with open(test_data['log_path'], 'w') as lt:
                popen = subprocess.Popen(shlex.split(run_test_command, posix=False), stdout=subprocess.PIPE, bufsize=1, 
                                         universal_newlines=True, stderr=subprocess.STDOUT)
                for line in popen.stdout:
                    print(line, end='')
                    lt.write(line)
            
            # Create result file
            part_res = WebResources().read_log_file(test_name)
            # print('part_res: ', part_res)
            self.create_test_result(test_name, part_res)
            
            # Create html file.
            Documentation().create_html_file(test_name)


    def create_test_script():
        '''
        Se crea el archivo con el nombre de la prueba la cual contiene la estructura inicial para desarrollar
        la prueba, puede ser con el enfoque tdd o bdd
        '''
        pass

    def download_test():
        '''
        Se descargan los datos de la prueba y se almacenan en el proyecto como archivos json con el nombre de la prueba
        en las carpetas test_approach y test_info.
        '''
    
    def create_test_result(self, test_name, partial_res):
        '''
        Crea el archivo con los resultados de la prueba realizada
        '''
        # Read the primary test info
        primary_test_data = WebResources().read_test_data(test_name, GlobalVars.TEST_APPROACH_DIR.value)
        temp_test_data = WebResources().read_test_data(test_name, GlobalVars.TEMP_DATA_DIR.value)

        test_result_file = os.path.join(GlobalVars.RESULTS_DIR.value, '{}_{}.json'.format(test_name, temp_test_data['test_start_date']))

        # Create the final result data
        test_result = TestResult(test_id=primary_test_data['test_id'],
                                 test_name=test_name,
                                 test_perform_date=temp_test_data['test_start_date'],
                                 test_duration_time=partial_res['test_perform_time'],
                                 test_result=partial_res['test_status'],
                                 test_errors=partial_res['test_errors'])


        with open(test_result_file, 'w') as tfr:
            json.dump(test_result._asdict(), tfr, indent=4)