# Hash tables: questions and answers

Runnable solutions with tests: [`contains_duplicate.py`](contains_duplicate.py), [`two_sum.py`](two_sum.py)

**Q1. Why use a set/dict instead of a list to check "have I seen this?"**
**A:** `x in list` scans every item, O(n). `x in set` / `x in dict` jumps straight to the item using a hash, O(1) on average. Inside a loop this is the difference between O(n²) and O(n).

---

**Q2. LC 217 Contains Duplicate: return True if any value repeats.**
```python
def contains_duplicate(nums):
    return len(set(nums)) < len(nums)
```
**A:** A set drops duplicates, so a shorter set means something repeated. **Time O(n), space O(n).**
Early-exit alternative (stops at the first repeat):
```python
def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
```
Trap: writing `seen = []` passes the tests but is O(n²), because `x in list` is a scan.

---

**Q3. LC 1 Two Sum, brute force.**
```python
def two_sum_brute(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
```
**A:** Check every pair. **Time O(n²), space O(1).**
Trap: `for j in range(...)` gives an index, so the value is `nums[j]`. Don't wrap it in `enumerate`.

---

**Q4. LC 1 Two Sum, optimised.**
```python
def two_sum(nums, target):
    seen = {}                       # value -> index
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
```
**A:** For each number, ask "has my partner `target - x` already appeared?" in O(1). **Time O(n), space O(n).**
Why check before storing: so `[3, 3], target 6` doesn't match 3 with itself.

---

**Q5. What trade-off does the hash map make?**
**A:** Spend O(n) extra memory to drop time from O(n²) to O(n).

## How to recognise it
- "Have I seen this before?" / duplicates / counts / frequency → set or dict
- "Find a pair that adds to X" in an **unsorted** array → dict of value → index
- Brute force has a nested loop where the inner loop is *searching* → replace the search with a hash lookup
