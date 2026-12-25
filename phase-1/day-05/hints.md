# Day 5 hints

1. **make_result:** return a dictionary written with `{ }`.
2. **get_status:** `get` accepts a default value.
3. **count_statuses:** the pattern from section 4.
4. **word_frequency:** the same pattern after `lower()` and `split()`.
5. **find_duplicates:** two steps. Count everything, then collect the items
   whose count is more than 1.
6. **most_common:** count, then use "best so far" on `counts.items()`.
7. **failed_names:** collector pattern. Append `result["name"]`.
8. **slowest_name:** keep the whole slowest dictionary, and return its name at
   the end.
9. **status_by_name:** start with `{}`. The key is `result["name"]`.
10. **merge_config:** start with an empty dictionary, copy `default` into it,
    then copy `custom` into it.
