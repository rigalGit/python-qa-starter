import exercises_day03 as ex


def uses(function, name):
    """True if the function's code uses this name, such as max or sum."""
    return name in function.__code__.co_names


def test_sum_to():
    assert not uses(ex.sum_to, "sum"), "Do not use sum() in sum_to"
    assert ex.sum_to(4) == 10
    assert ex.sum_to(1) == 1
    assert ex.sum_to(100) == 5050


def test_count_failed():
    assert ex.count_failed(["PASS", "FAIL", "FAIL"]) == 2
    assert ex.count_failed(["PASS"]) == 0
    assert ex.count_failed([]) == 0


def test_total_time():
    assert not uses(ex.total_time, "sum"), "Do not use sum() in total_time"
    assert ex.total_time([1, 2, 3]) == 6
    assert ex.total_time([]) == 0


def test_only_even():
    assert ex.only_even([1, 2, 3, 4]) == [2, 4]
    assert ex.only_even([1, 3]) == []


def test_find_max():
    assert not uses(ex.find_max, "max"), "Do not use max() in find_max"
    assert ex.find_max([3, 9, 2]) == 9
    assert ex.find_max([-5, -2, -9]) == -2
    assert ex.find_max([7]) == 7


def test_first_failure():
    assert ex.first_failure(["PASS", "FAIL", "FAIL"]) == 1
    assert ex.first_failure(["FAIL"]) == 0
    assert ex.first_failure(["PASS", "PASS"]) == -1


def test_factorial():
    assert ex.factorial(4) == 24
    assert ex.factorial(1) == 1
    assert ex.factorial(0) == 1


def test_number_steps():
    assert ex.number_steps(["Open", "Login"]) == ["1. Open", "2. Login"]
    assert ex.number_steps([]) == []


def test_times_table():
    table = ex.times_table(2)
    assert len(table) == 10
    assert table[0] == "2 x 1 = 2"
    assert table[9] == "2 x 10 = 20"
    assert ex.times_table(7)[2] == "7 x 3 = 21"


def test_triangle():
    assert ex.triangle(3) == ["*", "**", "***"]
    assert ex.triangle(1) == ["*"]
