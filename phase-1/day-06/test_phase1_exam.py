import phase1_exam as exam


def uses(function, name):
    """True if the function's code uses this name, such as max or sum."""
    return name in function.__code__.co_names


def test_grade():
    assert exam.grade(90) == "A"
    assert exam.grade(89) == "B"
    assert exam.grade(75) == "B"
    assert exam.grade(50) == "C"
    assert exam.grade(49) == "Fail"


def test_find_min():
    assert not uses(exam.find_min, "min"), "Do not use min() in find_min"
    assert not uses(exam.find_min, "sorted"), "Do not use sorted() in find_min"
    assert exam.find_min([4, 2, 9]) == 2
    assert exam.find_min([-1, -7, 3]) == -7


def test_count_above():
    assert exam.count_above([1, 5, 9, 5], 5) == 1
    assert exam.count_above([], 5) == 0


def test_sum_digits():
    assert exam.sum_digits(123) == 6
    assert exam.sum_digits(9) == 9


def test_reverse_words():
    assert exam.reverse_words("login page works") == "works page login"


def test_longest_word():
    assert exam.longest_word("run the automation suite") == "automation"
    assert exam.longest_word("one two") == "one"


def test_unique_items():
    assert exam.unique_items(["a", "b", "a"]) == ["a", "b"]
    assert exam.unique_items([]) == []
    items = ["login", "search", "login", "cart", "search", "pay", "logout", "profile"]
    expected = ["login", "search", "cart", "pay", "logout", "profile"]
    assert exam.unique_items(items) == expected


def test_common_items():
    assert exam.common_items(["UI", "API", "DB"], ["DB", "UI"]) == ["UI", "DB"]
    assert exam.common_items(["UI"], ["API"]) == []


def test_failure_rate():
    assert exam.failure_rate(["PASS", "FAIL", "PASS"]) == 33.3
    assert exam.failure_rate([]) == 0


def test_bugs_per_module():
    bugs = [
        {"id": 1, "module": "UI"},
        {"id": 2, "module": "API"},
        {"id": 3, "module": "UI"},
    ]
    assert exam.bugs_per_module(bugs) == {"UI": 2, "API": 1}
