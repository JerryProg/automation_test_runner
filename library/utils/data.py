import re

from datetime import datetime

from library.utils.resources import TestResources
from library.utils.global_var import GlobalVars
from library.utils.finder import Finder


class WebData:
    def test_evidence_format(test_name):
        # Get the needed data
        tmp_test_data = TestResources().read_test_data(test_name, GlobalVars.TEMP_DATA_DIR.value)

        p_test_data = TestResources().read_test_data(test_name, GlobalVars.TEST_APPROACH_DIR.value)        
        test_result_name = '{}_{}'.format(test_name, tmp_test_data['test_start_date'])

        img_paths = Finder().img_finder(test_result_name, GlobalVars.EVIDENCE_DIR.value)

        # Transform the data
        ts_actions = []
        ts_results = []
        iter = 0

        while iter < len(p_test_data['test_steps']):
            at ='{}a'.format(str(iter+1))
            rt = '{}r'.format(str(iter+1))

            action_img = [item for item in img_paths if at in item]
            if action_img:
                ts_actions.append(action_img[0])                    
            else:
                ts_actions.append('No action img')

            result_img = [item for item in img_paths if rt in item]
            if result_img:
                ts_results.append(result_img[0])                    
            else:
                ts_results.append('No result img')

            iter += 1
        # print(ts_results)
        
        test_evidence = []
        iter2 = 0
        while iter2 < len(p_test_data['test_steps']):
            t_evidence_item = {}
            t_evidence_item['step'] = p_test_data['test_steps'][iter2]['step']
            t_evidence_item['action'] = p_test_data['test_steps'][iter2]['action']
            t_evidence_item['action_img'] = ts_actions[iter2]
            t_evidence_item['result'] = p_test_data['test_steps'][iter2]['result']
            t_evidence_item['result_img'] = ts_results[iter2]

            test_evidence.append(t_evidence_item)
            iter2 += 1
        # print(test_evidence, len(test_evidence))

        return test_evidence
    
    def date_format(test_date):
        dt = re.split('-|_' ,test_date)
        # print(dt)
        td = datetime(int(dt[2]), int(dt[1]), int(dt[0]), int(dt[3]), int(dt[4]), int(dt[5]))
        test_formated_date = td.strftime('%A %d %B %Y, %H:%M:%S')

        return test_formated_date

