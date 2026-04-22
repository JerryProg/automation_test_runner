import os

from jinja2 import Environment, FileSystemLoader

from library.utils.resources import WebResources
from library.utils.global_var import GlobalVars
from library.utils.data import WebData
from library.utils.data_classes import TestHTMLContext


class Documentation:
    def create_html_file(self, test_name):
        # Create html context
        tmp_test_data = WebResources().read_test_data(test_name, GlobalVars.TEMP_DATA_DIR.value)

        test_result_name = '{}_{}'.format(test_name, tmp_test_data['test_start_date'])
        # print(test_result_name)
        result_data = WebResources().read_test_data(test_result_name, GlobalVars.RESULTS_DIR.value)

        p_test_data = WebResources().read_test_data(test_name, GlobalVars.TEST_APPROACH_DIR.value)

        test_evidence = WebData.test_evidence_format(test_name)
        test_date = WebData.date_format(tmp_test_data['test_start_date'])

        # Create html data context
        context = TestHTMLContext(title=test_result_name,
                                  test_perform_date=test_date,
                                  test_id=p_test_data['test_id'],
                                  test_name=test_name,
                                  test_url=p_test_data['test_url'],
                                  test_browser=p_test_data['test_browser'],
                                  result_data=result_data,
                                  test_evidence=test_evidence)

        # Create html file
        environment = Environment(loader=FileSystemLoader(GlobalVars.HTML_TEMPLATE_DIR.value))
        res_template = environment.get_template('test_result/main.html')

        html_name ='{}.html'.format(test_result_name)
        html_res_file = os.path.join(GlobalVars.HTML_DOCS_DIR.value, html_name)

        with open(html_res_file, mode='w', encoding='utf-8') as res_html:
            res_html.write(res_template.render(context._asdict()))

    def create_pdf_file():
        pass