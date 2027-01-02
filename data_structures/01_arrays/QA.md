# Arrays: questions and answers

Runnable solutions with tests: [`valid_palindrome.py`](valid_palindrome.py)

## Two pointers

**Q1. LC 125 Valid Palindrome, simple version.**
```python
def clean(s):
    out = ""
    for c in s:
        if c.isalnum():
            out += c.lower()
    return out

def is_palindrome_simple(s):
    cleaned = clean(s)
    return cleaned == cleaned[::-1]
```
**A:** Clean, then compare with the reverse. **Time O(n), space O(n)** (new cleaned and reversed strings).

---

**Q2. LC 125 Valid Palindrome, optimal (two pointers).**
```python
def is_palindrome(s):
    L, R = 0, len(s) - 1
    while L < R:
        if not s[L].isalnum():
            L += 1
        elif not s[R].isalnum():
            R -= 1
        elif s[L].lower() != s[R].lower():
            return False
        else:
            L += 1
            R -= 1
    return True
```
**A:** One pointer at each end, skip junk independently, compare, move inwards. **Time O(n), space O(1)** (only `L` and `R`).

---

**Q3. Why `while L < R` instead of looping over every index?**
**A:** It stops in the middle. Looping over all n indices checks every pair twice.

---

**Q4. Why can't one `enumerate` index replace `L` and `R`?**
**A:** Each side has to skip non-letters on its own. A single index forces both sides to move together.

---

**Q5. Traps I hit**
- Forgot to lowercase and drop non-alphanumerics (`'Madam'`, `'ab_a'` failed).
- `x += x` instead of `temp += x`: the helper returned `""`, so everything looked like a palindrome.
- Don't name a variable `str`; it hides the built-in.
- Said O(n) space for the two-pointer version: two overwritten ints are O(1).

## How to recognise two pointers
- Compare or pair items from **both ends** (palindrome, reverse, "pair in a **sorted** array that sums to X")
- You want O(1) extra space instead of building a copy
- Sorted input + looking for a pair → two pointers instead of a hash map
