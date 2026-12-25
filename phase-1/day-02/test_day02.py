import exercises_day02 as ex


def uses(function, name):
    """True if the function's code uses this name, such as max or sum."""
    return name in function.__code__.co_names


def test_is_ok():
    assert ex.is_ok(200) is True
    assert ex.is_ok(404) is False
    assert ex.is_ok(201) is False


def test_is_even():
    assert ex.is_even(4) is True
    assert ex.is_even(7) is False
    assert ex.is_even(0) is True


def test_bigger():
    assert not uses(ex.bigger, "max"), "Do not use max() in bigger"
    assert ex.bigger(3, 9) == 9
    assert ex.bigger(9, 3) == 9
    assert ex.bigger(-5, -2) == -2
    assert ex.bigger(5, 5) == 5


def test_biggest_of_three():
    assert not uses(ex.biggest_of_three, "max"), "Do not use max() here"
    assert ex.biggest_of_three(1, 2, 3) == 3
    assert ex.biggest_of_three(9, 2, 3) == 9
    assert ex.biggest_of_three(1, 8, 3) == 8
    assert ex.biggest_of_three(-3, -2, -1) == -1
    assert ex.biggest_of_three(5, 5, 1) == 5
    assert ex.biggest_of_three(5, 1, 5) == 5
    assert ex.biggest_of_three(1, 5, 5) == 5
    assert ex.biggest_of_three(4, 4, 4) == 4


def test_status_type():
    assert ex.status_type(200) == "success"
    assert ex.status_type(299) == "success"
    assert ex.status_type(301) == "redirect"
    assert ex.status_type(404) == "client error"
    assert ex.status_type(500) == "server error"
    assert ex.status_type(600) == "unknown"
    assert ex.status_type(199) == "unknown"
    assert ex.status_type(300) == "redirect"
    assert ex.status_type(399) == "redirect"
    assert ex.status_type(400) == "client error"
    assert ex.status_type(499) == "client error"
    assert ex.status_type(599) == "server error"


def test_severity():
    assert ex.severity(100, False) == "critical"
    assert ex.severity(100, True) == "major"
    assert ex.severity(99, False) == "minor"
    assert ex.severity(99, True) == "minor"
    assert ex.severity(500, True) == "major"


def test_can_release():
    assert ex.can_release(0, 95) is True
    assert ex.can_release(0, 94) is False
    assert ex.can_release(1, 100) is False


def test_login_message():
    assert ex.login_message("asha", "secret") == "OK"
    assert ex.login_message("", "secret") == "Username is required"
    assert ex.login_message("asha", "") == "Password is required"
    assert ex.login_message("", "") == "Username is required"


def test_fizzbuzz():
    assert ex.fizzbuzz(9) == "Fizz"
    assert ex.fizzbuzz(10) == "Buzz"
    assert ex.fizzbuzz(15) == "FizzBuzz"
    assert ex.fizzbuzz(7) == "7"
