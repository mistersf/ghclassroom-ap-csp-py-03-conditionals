from src.main import is_even, clamp, letter_grade

def test_is_even():
    assert is_even(0) is True
    assert is_even(3) is False
    assert is_even(-2) is True

def test_clamp():
    assert clamp(5, 0, 10) == 5
    assert clamp(-1, 0, 10) == 0
    assert clamp(999, 0, 10) == 10

def test_letter_grade():
    assert letter_grade(100) == "A"
    assert letter_grade(90) == "A"
    assert letter_grade(89) == "B"
    assert letter_grade(70) == "C"
    assert letter_grade(0) == "F"
