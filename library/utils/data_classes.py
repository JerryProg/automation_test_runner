from typing import NamedTuple


class TestInfo(NamedTuple):
    '''
    test device: Desktop, Mobile and Others
    test os: Windows, Linux, macOS, Unix, Android, iOS and Others
    test app: Web and Mobile
    test web browser: Chrome, Firefox, Edge, Safari and Others
    '''    
    test_id: str
    test_name: str
    test_creation_date: str

    test_device: str
    test_os: str
    test_app: str
    
    test_web_url: str
    test_web_browser: str
    
    test_steps : list[ dict[str, str | int] ]


class TestResult(NamedTuple):
    # test_id: str
    # test_name: str
    test_perform_date: str
    test_duration_time: str
    test_result: str = 'ok'
    test_errors: list[str] = ['no errors']


class TestHTMLContext(NamedTuple):
    title: str

    test_id: str
    test_name: str

    test_device: str
    test_os: str
    test_app: str
    
    test_web_url: str
    test_web_browser: str    
    test_perform_date: str
    
    result_data: dict[str, str]
    test_evidence: list[str]


class TestTempData(NamedTuple):
    log_path: str
    evidence_path: str
    result_path: str
    test_start_date: str