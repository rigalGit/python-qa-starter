# Day 5: Dictionaries

**Goal:** store data with names, count things and find duplicates. This is
the most useful data type for API testing and interviews.

## 1. Key and value

A list finds items by position. A dictionary finds them by name (key), like
column names in one database row.

```python
result = {"name": "Login", "status": "FAIL", "seconds": 2.5}
print(result["name"])
result["status"] = "PASS"
result["browser"] = "Chrome"
print(result)
```

```text
Login
{'name': 'Login', 'status': 'PASS', 'seconds': 2.5, 'browser': 'Chrome'}
```

The same line adds a new key or updates an existing one.

## 2. Missing keys

`result["owner"]` gives a `KeyError` if the key is not there. `get` is safer.

```python
result = {"name": "Login"}
print(result.get("owner"))
print(result.get("owner", "nobody"))
print("owner" in result)
```

```text
None
nobody
False
```

## 3. Looping

```python
config = {"browser": "Chrome", "env": "UAT"}
for key, value in config.items():
    print(f"{key} = {value}")
```

```text
browser = Chrome
env = UAT
```

A dictionary keeps its keys in the order you added them.

## 4. The counting pattern

This is SQL's `SELECT status, COUNT(*) ... GROUP BY status`. Learn it by
heart: it solves duplicates, word counts and character counts.

```python
statuses = ["PASS", "FAIL", "PASS"]
counts = {}
for status in statuses:
    counts[status] = counts.get(status, 0) + 1
print(counts)
```

```text
{'PASS': 2, 'FAIL': 1}
```

Read the middle line as: take the count so far, or 0 if it is new, add 1, and
save it.

## 5. A list of dictionaries

This is like a table: each dictionary is a row. API responses often look
like this.

```python
results = [
    {"name": "Login", "status": "PASS"},
    {"name": "Search", "status": "FAIL"},
]
for row in results:
    if row["status"] == "FAIL":
        print(row["name"])
```

```text
Search
```

## 6. Recognise only (20 minutes)

You need to read these, not master them today.

```python
point = (10, 20)
print(point[0])

unique = set(["UI", "API", "UI"])
print(len(unique))

attempt = 1
while attempt <= 3:
    print("Attempt", attempt)
    attempt += 1
```

```text
10
2
Attempt 1
Attempt 2
Attempt 3
```

- **Tuple** `( )`: like a list, but it cannot be changed.
- **Set**, written `{"UI", "API"}` or `set(a_list)`: keeps only unique
  values, with no fixed order. `{}` alone is an empty dictionary.
- **while**: repeats as long as the condition is true. Forgetting
  `attempt += 1` makes it run forever. Press `Ctrl+C` to stop it.

## Common mistakes

- `KeyError`: the key is missing or spelled differently. `"Status"` and
  `"status"` are different keys.
- `for x in config:` gives only keys. Use `.items()` for both.
- `backup = config` does not copy a dictionary. Both names now point to the
  same one, so changing `backup` also changes `config`. To copy, start with
  `{}` and add each key and value in a loop.

## Exercises

`python -m pytest phase-1/day-05`

## Interview question

**What is the difference between a list, a tuple, a set and a dictionary?**

> A list is ordered and can be changed. A tuple is ordered and cannot be
> changed. A set keeps only unique values. A dictionary stores key-value
> pairs. In testing, I would use a list for test names, a dictionary for one
> API record, and a set to get unique values.

## Done when

- [ ] All 10 tests pass
- [ ] You can write the counting pattern from memory
- [ ] You can find duplicates in a list from a blank file in 10 minutes
