from library.utils.command import Command
from library.utils.finder import Finder
from library.utils.tester import Tester


def main():
    # Create command for run test
    command_args = Command().create_command()
    # print(command_args)

    # Find the tests
    test_paths = Finder().test_finder(command_args.test_name)
    # print('paths de la prueba', test_paths)

    # Run test
    Tester().run_test(test_paths)


if __name__ == '__main__':
    main()
