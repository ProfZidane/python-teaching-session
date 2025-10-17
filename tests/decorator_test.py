from programs.decorator import compute_factorial
import pytest

@pytest.fixture
def factorial_function():
    return compute_factorial(2)


def test_compute_factorial(factorial_function):
    assert factorial_function == 2

def test_compute_factorial_zero():
    assert compute_factorial(0) == 1

def test_log_time_decorator(capsys):
    compute_factorial(5)
    captured = capsys.readouterr()
    assert "Starting the function execution..." in captured.out
    assert "Execution time:" in captured.out