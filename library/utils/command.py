import argparse


class Command:
    '''
    Command structure:
    python main.py run_test -tn <test_name>
    '''
    def create_command(self):
        '''
        Configuration of the parameters for the execution of automated testing
        '''
        parser = argparse.ArgumentParser(description='Command to run automated test')
        parser.add_argument('run_test', help='Fixed positional argument')
        parser.add_argument('--test-name', '-tn', type=str, nargs='+', 
                            help='Test name argument, all tests must be space separated')

        return parser.parse_args()
