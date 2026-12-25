# Day 6 hints

There are no hints for the exam. For the log analyser:

1. **parse_line:** `split(" ", 3)` gives four parts. Put them in a dictionary.
2. **count_levels:** the Day 5 counting pattern. The value to count is
   `parse_line(line)["level"]`.
3. **error_messages:** the collector pattern with an `if` on the level.
4. **build_summary:** call `count_levels(lines)` once, then use
   `.get("INFO", 0)` for each level.
