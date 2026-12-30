# Big-O: questions and answers

Runnable version with a self-checker: [`complexity_quiz.py`](complexity_quiz.py)

## Time complexity

**Q1. How many times does the return run (n = 4)? Big-O?**
```python
def first_item(arr):
    return arr[0]
```
**A:** 1 time · **O(1)**. No loop; one direct access regardless of size.

---

**Q2. How many prints (n = 4)? Big-O?**
```python
def print_all(arr):
    for x in arr:
        print(x)
```
**A:** 4 · **O(n)**. One loop over all n items.

---

**Q3. How many comparisons (n = 4, no duplicates)? Big-O?**
```python
def has_duplicate(phones):
    n = len(phones)
    for i in range(n):
        for j in range(i + 1, n):
            if phones[i] == phones[j]:
                return True
    return False
```
**A:** 6 (3 + 2 + 1 + 0) · **O(n²)**. `j` starts at `i + 1`, so it is a triangle, n(n-1)/2, not the full n × n grid. Dropping the ½ still gives O(n²).

---

**Q4. How many prints (n = 4)? Big-O?**
```python
def two_loops(arr):
    for x in arr:
        print(x)
    for x in arr:
        print(x * 2)
```
**A:** 8 · **O(n)**. Loops one after another add: n + n = 2n → O(n). Not O(n²).

---

**Q5. How many times does the halving line run (n = 16)? Big-O?**
```python
def halving(n):
    while n > 1:
        n = n // 2
```
**A:** 4 (16 → 8 → 4 → 2 → 1) · **O(log n)**. Count the halvings, not the value after halving.

---

**Q6. How many prints (n = 4)? Big-O?**
```python
def three_per_item(arr):
    for x in arr:
        for k in range(3):
            print(x, k)
```
**A:** 12 · **O(n)**. Nested, but the inner loop is a fixed 3: n × 3 = 3n → O(n).

## Space complexity

**Q7. Extra space of `has_duplicate` (Q3)?**
**A:** **O(1)**. Only `n`, `i`, `j`, however long the list is. Two loops cost time, not space.

---

**Q8. Extra space?**
```python
def total(arr):
    s = 0
    for x in arr:
        s += x
    return s
```
**A:** **O(1)**. `s` is overwritten, never grows.

---

**Q9. Extra space?**
```python
def doubled(arr):
    out = []
    for x in arr:
        out.append(x * 2)
    return out
```
**A:** **O(n)**. `out` gets one new item per loop, ending with n items.

## Cheat sheet

| Pattern in code | Big-O |
|---|---|
| No loop | O(1) |
| One loop over n | O(n) |
| Loop inside loop, both over n | O(n²) |
| Halve each step | O(log n) |
| Loops one after another | Add → keep the biggest |
| Variable overwritten | O(1) space |
| List / set / dict grows with n | O(n) space |
