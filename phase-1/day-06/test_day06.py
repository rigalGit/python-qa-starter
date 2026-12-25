import exercises_day06 as ex
from sample_log import LOG_LINES

OTHER_LINES = [
    "2026-01-06 09:00:00 ERROR Disk full",
    "2026-01-06 09:00:05 INFO No ERROR found in backup",
]


def test_parse_line():
    assert ex.parse_line("2026-01-05 10:00:01 INFO Server started") == {
        "date": "2026-01-05",
        "time": "10:00:01",
        "level": "INFO",
        "message": "Server started",
    }


def test_count_levels():
    assert ex.count_levels(LOG_LINES) == {"INFO": 3, "WARNING": 1, "ERROR": 2}
    assert ex.count_levels(OTHER_LINES) == {"ERROR": 1, "INFO": 1}
    assert ex.count_levels([]) == {}


def test_error_messages():
    assert ex.error_messages(LOG_LINES) == [
        "Database connection timeout",
        "Payment service unavailable",
    ]
    assert ex.error_messages(OTHER_LINES) == ["Disk full"]


def test_build_summary():
    expected = "Total: 6 | INFO: 3 | WARNING: 1 | ERROR: 2"
    assert ex.build_summary(LOG_LINES) == expected
    one_line = ["2026-01-05 10:00:01 INFO Server started"]
    assert ex.build_summary(one_line) == "Total: 1 | INFO: 1 | WARNING: 0 | ERROR: 0"
