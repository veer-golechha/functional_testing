import io
from contextlib import redirect_stdout
from typing import Any, Callable, List, Tuple

from ..aesthetics.styles import bcolors
from ..types.data_models import Testcase, Testresult


class Test:
    def __init__(
        self,
        *,
        func: Callable[[Any], Any],
        testcases: List[Testcase],
        debugging: bool = False,
        debug_all: bool = False,
        unordered_check: bool = False,
        type_check: bool = False,
    ) -> None:
        """Test class initializer, handles the testing of the functional code in given testcases.

        Args:
            func (Callable[[Any], Any]): Function to be tested.
            testcases (List[Testcase]): List of testcase objects, defing the tests (ex. return value of function given some input)
            debugging (bool, optional): If True, shows verbose view of test statuses along with debugging values for failed testcases. Defaults to False.
            debug_all (bool, optional): If True, shows verbose view of test statuses along with debugging values for all testcases. Defaults to False.
            unordered_check (bool, optional): If True, overrides the main value equality check, matches the sorted string representation of actual return value and expected return value. Defaults to False.
            type_check (bool, optional): If True, matches the expected types of parameters and return values of function, with the types of given parameters and evaluated return value as an extra check. Defaults to False.
        """
        self.func = func
        self.testcases = testcases
        self.debugging = debugging
        self.debug_all = debug_all
        self.unordered_check = unordered_check

        self.testresults: List[Testresult] = []

    def _capture_func_output(self, *args, **kwargs) -> Tuple[str, Any]:
        f = io.StringIO()
        with redirect_stdout(f):
            res = self.func(*args, **kwargs)
        return f.getvalue(), res

    def _prepare_testresults(self) -> bool:
        if not self.testcases:
            print(
                f"{bcolors.WARNING}No Testcases available for testing{bcolors.ENDC}\n"
            )
            return False

        for i, case in enumerate(self.testcases, start=1):
            try:
                args, kwargs, expected_result = (
                    case.args,
                    case.kwargs,
                    case.expected_result,
                )
                expected_error = case.expected_error
                expected_stdout = case.expected_stdout

                # capturing output of the function in console and returning value of the function
                captured_stdout, actual_result = (
                    "",
                    None,
                )  # initialization, in case expcetion raised during function call
                captured_stdout, actual_result = self._capture_func_output(
                    *args, **kwargs
                )

                # Test evaluations
                # checks if actual function result and expected result match
                assert_ans = None
                if not self.unordered_check:
                    assert_ans = expected_result == actual_result
                else:
                    assert_ans = sorted(str(expected_result)) == sorted(
                        str(actual_result)
                    )
                # checks if actual function output to console and expected output to console match
                assert_stdout = True  # initialization, assuming stdout is not given
                if expected_stdout:
                    assert_stdout = expected_stdout == captured_stdout

                # Testcase result
                passed_status = assert_ans and assert_stdout

                self.testresults.append(
                    Testresult(
                        expected_result=expected_result,
                        parameters={"args": args, "kwargs": kwargs},
                        expected_error=expected_error,
                        expected_stdout=expected_stdout,
                        test_no=i,
                        captured_stdout=captured_stdout,
                        actual_result=actual_result,
                        captured_error=None,
                        passed_status=passed_status,
                    )
                )
            except Exception as captured_error:
                # checks if expected error and raised error are the same type
                assert_error_type = isinstance(captured_error, type(expected_error))

                # checks if error messages match
                assert_error_message = False
                if assert_error_type:
                    assert_error_message = expected_error.args == captured_error.args

                # Testcase result
                passed_status = assert_error_type and assert_error_message

                self.testresults.append(
                    Testresult(
                        expected_result=expected_result,
                        parameters={"args": args, "kwargs": kwargs},
                        expected_error=expected_error,
                        expected_stdout=expected_stdout,
                        test_no=i,
                        captured_stdout=captured_stdout,
                        actual_result=actual_result,
                        captured_error=captured_error,
                        passed_status=passed_status,
                    )
                )
        return True

    def _show_testresults(self) -> None:
        print(
            f"{bcolors.UNDERLINE}Testcases{bcolors.ENDC}: {len([1 for result in self.testresults if result.passed_status])} / {len(self.testresults)} passed"
        )
        print("-" * 25)

        if self.debugging or self.debug_all:
            for result in self.testresults:
                if result.passed_status:
                    if self.debug_all:
                        print(
                            f"\nDebugging Values (Test{result.test_no}):\n"
                            "-------------------------\n"
                            f"{result.expected_result=}\n{result.actual_result=}\n"
                            f"{result.parameters=}"
                        )
                        if result.expected_stdout:
                            print(
                                f"{result.expected_stdout=}\n{result.captured_stdout=}"
                            )
                        if result.expected_error:
                            print(f"{result.expected_error=}\n{result.captured_error=}")
                        print("-" * 25)
                    print(
                        f"Test{result.test_no}: {bcolors.OKGREEN}passed{bcolors.ENDC}"
                    )
                else:
                    print(
                        f"\nDebugging Values (Test{result.test_no}):\n"
                        "-------------------------\n"
                        f"{result.expected_result=}\n{result.actual_result=}\n"
                        f"{result.parameters=}"
                    )
                    if result.expected_stdout:
                        print(f"{result.expected_stdout=}\n{result.captured_stdout=}")
                    if result.expected_error or result.captured_error:
                        print(f"{result.expected_error=}\n{result.captured_error=}")
                    print("-" * 25)
                    print(f"Test{result.test_no}: {bcolors.FAIL}failed{bcolors.ENDC}")
                print("-" * 25)
        print()

    def run(self) -> None:
        print(
            f"\n{bcolors.TITLE}Running tests for '{self.func.__name__}()'{bcolors.ENDC}"
        )
        print("-" * 25)
        if not self._prepare_testresults():
            return
        self._show_testresults()
