# Day 3 hints

1. **sum_to:** counter pattern with `range(1, n + 1)`. Why `n + 1`?
2. **count_failed:** the example in section 3, inside a function.
3. **total_time:** add the item itself, not 1.
4. **only_even:** collector pattern plus yesterday's `is_even` check.
5. **find_max:** "best so far", starting from `numbers[0]`.
6. **first_failure:** use `enumerate`. Where must `return -1` go: inside or
   after the loop?
7. **factorial:** like `sum_to`, but multiply. What must you start from, 0 or 1?
8. **number_steps:** `enumerate(steps, start=1)` and an f-string.
9. **times_table:** `range(1, 11)`. You can calculate inside `{}`.
10. **triangle:** row 1 has 1 star, row 2 has 2 stars.
