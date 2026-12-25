import exercises_day01 as ex


def test_full_name():
    assert ex.full_name("Asha", "Rao") == "Asha Rao"
    assert ex.full_name("Test", "User") == "Test User"


def test_remaining_tests():
    assert ex.remaining_tests(50, 20) == 30
    assert ex.remaining_tests(10, 10) == 0


def test_next_number():
    assert ex.next_number("41") == 42
    assert ex.next_number("0") == 1


def test_build_url():
    assert ex.build_url("localhost", 8080) == "http://localhost:8080"
    assert ex.build_url("uat-server", 80) == "http://uat-server:80"


def test_pass_percentage():
    assert ex.pass_percentage(2, 3) == 66.67
    assert ex.pass_percentage(50, 50) == 100


def test_result_line():
    assert ex.result_line("Login", "PASS", 2.5) == "Login: PASS in 2.5s"
    assert ex.result_line("Search", "FAIL", 4) == "Search: FAIL in 4s"


def test_format_duration():
    assert ex.format_duration(125) == "2m 5s"
    assert ex.format_duration(59) == "0m 59s"


def test_average_time():
    assert ex.average_time(100, 200, 250) == 183.3
    assert ex.average_time(10, 10, 10) == 10
