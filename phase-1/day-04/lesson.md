# Day 4: Strings and lists

**Goal:** clean text, cut it into parts, and pick what you need. Automation
does this constantly with logs, page text and API data.

## 1. String methods

```python
text = "  Login Failed  "
print(text.strip())
print(text.strip().lower())
print(text.strip().upper())
print(text.strip().replace("Failed", "Passed"))
```

```text
Login Failed
login failed
LOGIN FAILED
Login Passed
```

A method is a function that belongs to a value: `value.method()`. Strings
never change. Each method gives you a **new** string, so save the result:
`text = text.strip()`.

## 2. Searching in text

```python
message = "ERROR: Login failed"
print("Login" in message)
print(message.startswith("ERROR"))
print(message.endswith(".csv"))
print(len("Login"))
```

```text
True
True
False
5
```

`"Login" in message` works like SQL's `LIKE '%Login%'`.

## 3. split and join

`split` cuts text into a list. `join` puts a list back into text.

```python
line = "TC01,Login,PASS"
parts = line.split(",")
print(parts)
print(parts[1])
print(" | ".join(parts))
print("  one   two ".split())
print("ERROR Login failed again".split(" ", 1))
```

```text
['TC01', 'Login', 'PASS']
Login
TC01 | Login | PASS
['one', 'two']
['ERROR', 'Login failed again']
```

- `split()` with nothing inside splits on any amount of space.
- `split(" ", 1)` cuts only once, and the rest stays together.

## 4. Index and slice

Works the same for text and lists. Positions start at 0, and -1 is the last.

```python
word = "Python"
print(word[0])
print(word[-1])
print(word[0:3])
print(word[2:])
print(word[::-1])
```

```text
P
n
Pyt
thon
nohtyP
```

`[0:3]` stops before position 3, just like `range`. `[::-1]` reverses. Learn
the loop version too, because interviewers may ask for it "without slicing".

## 5. Looping over text

```python
result = ""
for letter in "abc":
    result = letter + result
    print(result)
```

```text
a
ba
cba
```

Each new letter goes in **front**, so the text comes out reversed.

## 6. Working with lists

```python
bugs = ["UI", "API"]
bugs.append("DB")
print(bugs)
bugs[0] = "Mobile"
bugs.remove("API")
print(bugs)
print("DB" in bugs)
print("API" not in bugs)
print(len(bugs))
```

```text
['UI', 'API', 'DB']
['Mobile', 'DB']
True
True
2
```

Lists **can** be changed and strings cannot. This is a common interview
question: lists are mutable, strings are immutable.

## Common mistakes

- `text.strip()` alone on a line does nothing useful. Save the result.
- `IndexError` means the position does not exist. A list of 3 has 0, 1, 2.
- `items = items.append("x")` gives `None`. Write only `items.append("x")`.

## Exercises

`python -m pytest phase-1/day-04`

## Interview question

**How do you reverse a string in Python?**

> The short way is slicing: `text[::-1]`. Without slicing, I loop over the
> letters and add each new letter to the front of a result string.

Write both versions while you say it.

## Done when

- [ ] All 10 tests pass
- [ ] You can reverse a string in two ways
- [ ] You can pull the status out of `"TC01,Login,PASS"` without notes
