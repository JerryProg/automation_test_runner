import subprocess
import shlex

from library.utils.resources import TestResources
from library.utils.global_var import GlobalVars
from library.utils.documentation import Documentation


class Tester:
    def run_test(self, test_paths):
        '''
        Función que crea el comando para ejecutar la prueba con unittest
        '''
        for t_path in test_paths:
            at = t_path.split('/')
            
            # Get the test name            
            test_name = at[-1]

            # If test ends with py extension, delete it
            if test_name.endswith('.py'):
                test_name = test_name.replace('.py', '')

            TestResources().create_evidence_resources(test_name)

            test_data = TestResources().read_test_data(test_name, GlobalVars.TEMP_DATA_DIR.value)
            # print('Test temp data:', test_data)

            run_test_command = 'python -m unittest -v -f {}'.format(t_path)
            
            with open(test_data['log_path'], 'w') as lt:
                popen = subprocess.Popen(shlex.split(run_test_command, posix=False), stdout=subprocess.PIPE, bufsize=1, 
                                         universal_newlines=True, stderr=subprocess.STDOUT)
                for line in popen.stdout:
                    print(line, end='')
                    lt.write(line)
            
            # Create result file
            part_res = TestResources().read_log_file(test_name)
            # print('part_res: ', part_res)
            TestResources().create_test_result(test_name, part_res)
            
            # Create html file.
            Documentation().create_html_file(test_name)

    
