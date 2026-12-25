"""Day 4 solutions. Try the exercises and hints first."""


def clean_username(text):
    return text.strip().lower()


def count_words(text):
    return len(text.split())


def reverse_text(text):
    result = ""
    for letter in text:
        result = letter + result
    return result


def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def count_vowels(text):
    count = 0
    for letter in text.lower():
        if letter in "aeiou":
            count += 1
    return count


def get_log_level(line):
    return line.split()[2]


def get_log_message(line):
    # Cut 3 times: date, time, level, and everything else.
    return line.split(" ", 3)[3]


def file_extension(filename):
    if "." not in filename:
        return ""
    return filename.split(".")[-1].lower()


def csv_to_list(line):
    result = []
    for value in line.split(","):
        result.append(value.strip())
    return result


def title_case(text):
    result = []
    for word in text.split():
        result.append(word[0].upper() + word[1:].lower())
    return " ".join(result)
