"""Day 5 exercises. Replace each `pass` with your own code."""

# In these exercises, `results` is a list of dictionaries such as:
# [{"name": "Login", "status": "PASS", "seconds": 2.5}, ...]


# 1. Return a dictionary with the keys "name" and "status".
#    make_result("Login", "PASS") -> {"name": "Login", "status": "PASS"}
def make_result(name, status):
    pass


# 2. Return the "status" of one result, or "NOT RUN" if the key is missing.
def get_status(result):
    pass


# 3. Count each status.
#    count_statuses(["PASS", "FAIL", "PASS"]) -> {"PASS": 2, "FAIL": 1}
def count_statuses(statuses):
    pass


# 4. Count each word. Ignore capital letters.
#    word_frequency("Error error ok") -> {"error": 2, "ok": 1}
def word_frequency(text):
    pass


# 5. Return the items that appear more than once, each listed once, in the
#    order they first appear.
#    find_duplicates(["a", "b", "a", "b", "c"]) -> ["a", "b"]
def find_duplicates(items):
    pass


# 6. Return the item that appears most often. If there is a tie, return the
#    one that appears first.
def most_common(items):
    pass


# 7. Return a list of the names of all results with status "FAIL".
def failed_names(results):
    pass


# 8. Return the name of the slowest test. The list is never empty.
def slowest_name(results):
    pass


# 9. Turn the list into one dictionary of name -> status.
#    [{"name": "Login", "status": "PASS"}] -> {"Login": "PASS"}
def status_by_name(results):
    pass


# 10. Return a NEW dictionary with all default settings, replaced by the
#     custom ones where given. Do not change `default` or `custom`.
#     merge_config({"env": "TEST", "retries": 1}, {"env": "UAT"})
#         -> {"env": "UAT", "retries": 1}
def merge_config(default, custom):
    pass
