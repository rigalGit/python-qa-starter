# Day 4 hints

1. **clean_username:** methods can be chained: `text.strip().lower()`.
2. **count_words:** `split()` gives a list. `len()` counts it.
3. **reverse_text:** see section 5 of the lesson.
4. **is_palindrome:** clean the text first, then compare it with its reverse.
5. **count_vowels:** `letter in "aeiou"` checks one letter.
6. **get_log_level:** split the line. Which position holds the level?
7. **get_log_message:** `split(" ", 3)` cuts only 3 times.
8. **file_extension:** handle "no dot" first. The last part is at `[-1]`.
9. **csv_to_list:** split on `","`, then use the collector pattern with `strip()`.
10. **title_case:** for each word, `word[0]` is the first letter and `word[1:]`
    is the rest. Collect the words, then `" ".join(...)`.
