# Functional Testing Suite

A lightweight, black-box testing utility built entirely with Python built-in modules. Designed for rapid validation of function logic, standard output, and exception handling without the overhead of external frameworks.

## Key Features

- Multi assertion support by validating return values, stdout captures and expected exeptions in a single testcase.
- Flexible matching (`unordered_check`) lets you compare collections based on content rather than strict index positioning.
- Verbose debugging interface with traceback support for granular feedback on internal states, values and test status.

## Parameters

### *Test(func, testcases, debugging, debug_all, unordered_check, type_check)*

- `func` (Callable[[Any], Any]): Function to be tested.
- `testcases` (List[Testcase]): List of testcase objects, defing the tests (ex. return value of function given some input)
- `debugging` (bool, optional): If True, shows verbose view of test statuses along with debugging values for failed testcases. Defaults to False.
- `debug_all` (bool, optional): If True, shows verbose view of test statuses along with debugging values for all testcases. Defaults to False.
- `unordered_check` (bool, optional): If True, overrides the main value equality check, matches the sorted string representation of actual return value and expected return value. Defaults to False.
- `type_check` (bool, optional): If True, matches the expected types of parameters and return values of function, with the types of given parameters and evaluated return value as an extra check. Defaults to False.

**NOTE**: All parameters are to passed as keyword arguments.

### *Testcase(args, kwargs, expected_result, expected_error, expected_stdout)*

- `args` (Tuple, optional): A sequence of positional arguments to be unpacked and passed into the target function. Defaults to an empty tuple `()`.
- `kwargs` (Dict, optional): A mapping of keyword arguments for named parameter injection into the target function. Defaults to an empty dictionary `{}`.
- `expected_result` (Any, optional): Expected return value of the function to be tested. Defaults to None.
- `expected_error` (Exception, optional): Particular exception class object (e.g., TypeError, ValueError) that the function is expected to raise.
- `expected_stdout` (str, optional): Exact string literal expected from the console output during function execution, captured via stdout redirection.

**NOTE**: All parameters are to passed as keyword arguments.

## Usage and Examples

```python
# imports
from functional_testing import Test, Testcase

# function to be tested
def some_func(a: int, b: int) -> int:
    return a + b

# defining testcases
testcases = [
    Testcase(args=(5, 6), expected_result=11),  # passes
    Testcase(args=(5, 6), expected_result=12),  # fails
]

# running the testing utility
test = Test(func=some_func, testcases=testcases, debugging=True)
test.run()
```

```python
# imports
from functional_testing import Test, Testcase

# function to be tested
def some_func():
    raise Exception("oh no...")

# defining testcases
testcases = [
    Testcase(expected_error=Exception("oh no...")),         # passes
    Testcase(expected_error=ValueError("other exception")), # fails
]

# running the testing utility
test = Test(func=some_func, testcases=testcases, debugging=True)
test.run()
```

```python
# imports
from functional_testing import Test, Testcase

# function to be tested
def some_func():
    print("hello world")

# defining testcases
testcases = [
    Testcase(expected_stdout="hello world\n"),  # passes
    Testcase(expected_stdout="helloworld"),     # fails
    Testcase(expected_stdout="hello world"),    # fails
]

# running the testing utility
test = Test(func=some_func, testcases=testcases, debugging=True)
test.run()
```

## Setup

#### Build Package

Create distribution file to install it on your machine. To build the package, run the following command

```bash
uv build
```

**NOTE**: Run the command while in the same directory as the `pyproject.toml` file.

#### Install Built Package

Install the built package, using the following command

```bash
pip install dist\functional_testing-0.1.0-py3-none-any.whl
```