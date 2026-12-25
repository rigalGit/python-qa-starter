"""Phase 1 exam solutions. Open only after you have finished."""


def grade(score):
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 50:
        return "C"
    return "Fail"


def find_min(numbers):
    smallest = numbers[0]
    for number in numbers:
        if number < smallest:
            smallest = number
    return smallest


def count_above(numbers, limit):
    count = 0
    for number in numbers:
        if number > limit:
            count += 1
    return count


def sum_digits(number):
    total = 0
    for digit in str(number):
        total += int(digit)
    return total


def reverse_words(sentence):
    return " ".join(sentence.split()[::-1])


def longest_word(sentence):
    longest = ""
    for word in sentence.split():
        if len(word) > len(longest):
            longest = word
    return longest


def unique_items(items):
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result


def common_items(first, second):
    result = []
    for item in first:
        if item in second:
            result.append(item)
    return result


def failure_rate(statuses):
    if not statuses:
        return 0
    failed = 0
    for status in statuses:
        if status == "FAIL":
            failed += 1
    return round(failed / len(statuses) * 100, 1)


def bugs_per_module(bugs):
    counts = {}
    for bug in bugs:
        module = bug["module"]
        counts[module] = counts.get(module, 0) + 1
    return counts
