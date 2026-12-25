"""Day 5 solutions. Try the exercises and hints first."""


def make_result(name, status):
    return {"name": name, "status": status}


def get_status(result):
    return result.get("status", "NOT RUN")


def count_statuses(statuses):
    counts = {}
    for status in statuses:
        counts[status] = counts.get(status, 0) + 1
    return counts


def word_frequency(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def find_duplicates(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1

    # A dictionary remembers the order in which keys were added.
    duplicates = []
    for item, count in counts.items():
        if count > 1:
            duplicates.append(item)
    return duplicates


def most_common(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1

    best_item = None
    best_count = 0
    for item, count in counts.items():
        # Using > and not >= keeps the first item when there is a tie.
        if count > best_count:
            best_item = item
            best_count = count
    return best_item


def failed_names(results):
    names = []
    for result in results:
        if result["status"] == "FAIL":
            names.append(result["name"])
    return names


def slowest_name(results):
    slowest = results[0]
    for result in results:
        if result["seconds"] > slowest["seconds"]:
            slowest = result
    return slowest["name"]


def status_by_name(results):
    statuses = {}
    for result in results:
        statuses[result["name"]] = result["status"]
    return statuses


def merge_config(default, custom):
    merged = {}
    for key, value in default.items():
        merged[key] = value
    for key, value in custom.items():
        merged[key] = value
    return merged
