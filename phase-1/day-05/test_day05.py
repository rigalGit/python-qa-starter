import exercises_day05 as ex

RESULTS = [
    {"name": "Login", "status": "PASS", "seconds": 2.5},
    {"name": "Search", "status": "FAIL", "seconds": 7.1},
    {"name": "Logout", "status": "FAIL", "seconds": 0.9},
]


def test_make_result():
    assert ex.make_result("Login", "PASS") == {"name": "Login", "status": "PASS"}


def test_get_status():
    assert ex.get_status({"name": "Login", "status": "PASS"}) == "PASS"
    assert ex.get_status({"name": "Login"}) == "NOT RUN"


def test_count_statuses():
    assert ex.count_statuses(["PASS", "FAIL", "PASS"]) == {"PASS": 2, "FAIL": 1}
    assert ex.count_statuses([]) == {}


def test_word_frequency():
    assert ex.word_frequency("Error error ok") == {"error": 2, "ok": 1}


def test_find_duplicates():
    assert ex.find_duplicates(["a", "b", "a", "b", "c"]) == ["a", "b"]
    assert ex.find_duplicates(["a", "b", "b", "a"]) == ["a", "b"]
    assert ex.find_duplicates([3, 3, 3]) == [3]
    assert ex.find_duplicates(["a", "b"]) == []


def test_most_common():
    assert ex.most_common(["UI", "API", "API"]) == "API"
    assert ex.most_common(["UI", "API"]) == "UI"


def test_failed_names():
    assert ex.failed_names(RESULTS) == ["Search", "Logout"]
    assert ex.failed_names([]) == []


def test_slowest_name():
    assert ex.slowest_name(RESULTS) == "Search"


def test_status_by_name():
    expected = {"Login": "PASS", "Search": "FAIL", "Logout": "FAIL"}
    assert ex.status_by_name(RESULTS) == expected


def test_merge_config():
    default = {"env": "TEST", "retries": 1}
    custom = {"env": "UAT", "browser": "Edge"}
    expected = {"env": "UAT", "retries": 1, "browser": "Edge"}
    assert ex.merge_config(default, custom) == expected
    assert default == {"env": "TEST", "retries": 1}, "default was changed"
    assert custom == {"env": "UAT", "browser": "Edge"}, "custom was changed"
