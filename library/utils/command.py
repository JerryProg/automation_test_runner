import argparse


class Command:
    def create_command():
        '''
        Function to create a command for run a test
        Command structure:
            python main.py run_test -tn <test_name>
        '''
        parser = argparse.ArgumentParser(description='Command to run test')
        parser.add_argument('run_test', help='Positional argument')
        parser.add_argument('--test-name', '-tn', type=str, nargs='+', help='Test name argument')

        return parser.parse_args()
