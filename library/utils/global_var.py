import os

from enum import Enum


class GlobalVars(Enum):
    '''
    Write all needed directories paths and constants from the project
    '''
    # Directories
    BASE_DIR = os.getcwd()
    
    TEST_DIR = os.path.join(BASE_DIR, 'test_scripts')
    TEST_DATA_DIR = os.path.join(BASE_DIR, 'test_info', 'test_data')
    
    TEST_APPROACH_DIR = os.path.join(BASE_DIR, 'test_approach')

    LOG_DIR = os.path.join(BASE_DIR, 'outputs', 'logs')
    EVIDENCE_DIR = os.path.join(BASE_DIR, 'outputs', 'evidence')
    RESULTS_DIR = os.path.join(BASE_DIR, 'outputs', 'results')
    DOCS_DIR = os.path.join(BASE_DIR, 'outputs', 'docs')
    TEMP_DATA_DIR = os.path.join(BASE_DIR, 'outputs', 'temp_data')

    HTML_TEMPLATE_DIR = os.path.join(BASE_DIR, 'templates')
    HTML_DOCS_DIR = os.path.join(DOCS_DIR, 'html')

    PDF_DOCS_DIR = os.path.join(DOCS_DIR, 'pdf')

    TEST_MOBILE_INFO_DIR = os.path.join(BASE_DIR, 'test_info', 'mobile_capabilities')    

    


# if __name__ == '__main__':
#     gv = GlobalVars
#     print(gv.APP_TYPES.value)