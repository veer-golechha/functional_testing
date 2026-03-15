from dataclasses import dataclass, field
from typing import Any, Dict, Tuple


@dataclass(kw_only=True)
class Testcase:
    args: Tuple = field(default_factory=tuple)
    kwargs: Dict = field(default_factory=dict)
    expected_result: Any = None
    expected_error: Exception = None
    expected_stdout: str = ""


@dataclass
class Testresult:
    expected_result: Any
    parameters: Tuple
    expected_error: Exception
    expected_stdout: str
    test_no: int
    captured_stdout: str
    actual_result: Any
    captured_error: Exception | None
    passed_status: bool
