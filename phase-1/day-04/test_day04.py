import inspect

import exercises_day04 as ex

LOG = "2026-01-05 10:15:00 ERROR Login failed"


def uses(function, name):
    """True if the function's code uses this name, such as max or sum."""
    return name in function.__code__.co_names


def uses_reverse_slice(function):
    """True if the function's code contains [::-1]."""
    return "[::-1]" in inspect.getsource(function).replace(" ", "")


def test_clean_username():
    assert ex.clean_username("  Asha.Rao ") == "asha.rao"
    assert ex.clean_username("ADMIN") == "admin"


def test_count_words():
    assert ex.count_words("login  page works") == 3
    assert ex.count_words("") == 0


def test_reverse_text():
    assert not uses_reverse_slice(ex.reverse_text), "Do not use [::-1] here"
    assert ex.reverse_text("abc") == "cba"
    assert ex.reverse_text("") == ""


def test_is_palindrome():
    assert ex.is_palindrome("Nurses run") is True
    assert ex.is_palindrome("Madam") is True
    assert ex.is_palindrome("Tester") is False


def test_count_vowels():
    assert ex.count_vowels("Automation") == 6
    assert ex.count_vowels("API") == 2
    assert ex.count_vowels("xyz") == 0


def test_get_log_level():
    assert ex.get_log_level(LOG) == "ERROR"
    assert ex.get_log_level("2026-01-05 10:16:00 INFO Server started") == "INFO"


def test_get_log_message():
    assert ex.get_log_message(LOG) == "Login failed"
    line = "2026-01-05 10:16:00 INFO Server started on port 80"
    assert ex.get_log_message(line) == "Server started on port 80"


def test_file_extension():
    assert ex.file_extension("results.csv") == "csv"
    assert ex.file_extension("Report.final.CSV") == "csv"
    assert ex.file_extension("README") == ""


def test_csv_to_list():
    assert ex.csv_to_list("TC01, Login ,PASS") == ["TC01", "Login", "PASS"]
    assert ex.csv_to_list("one") == ["one"]
    line = "TC02, Reset password , FAIL"
    assert ex.csv_to_list(line) == ["TC02", "Reset password", "FAIL"]


def test_title_case():
    assert not uses(ex.title_case, "title"), "Do not use .title() here"
    assert not uses(ex.title_case, "capitalize"), "Do not use .capitalize()"
    assert ex.title_case("lOGIN page") == "Login Page"
    assert ex.title_case("a test") == "A Test"
