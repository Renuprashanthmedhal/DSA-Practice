# DSA Notes

One entry per topic. Reviews are due on day 1, day 3 and day 7 after learning.

<!-- Template:
## <Topic>
Learned: YYYY-MM-DD · Reviews: day 1 ⬜ day 3 ⬜ day 7 ⬜
- **Recognise when:** …
- **Core idea (one line):** …
- **Template code:** (short)
- **Complexity:** …
- **Edge cases / traps:** …
- **Problems I solved:** …
- **Interview line:** …
-->

## Big-O and complexity
Learned: 2026-12-30 · Confidence: 3/5 · Reviews: day 1 ⬜ (missed) day 3 ✅ (2027-01-02) day 7 ⬜
- **Recognise when:** every problem. Always state time AND space at the end of a solution.
- **Core idea (one line):** how fast the work (time) or new storage (space) grows as input n grows.
- **Template (reading code):**
  - no loop → O(1)
  - one loop over n → O(n)
  - loop inside loop, both over n → O(n²)
  - halve each step → O(log n) ("how many times can I halve it?" 16 → 4, 1M → ~20)
  - loops one after another → add (n + n = O(n))
  - nested loops → multiply by what the inner loop depends on (n × 3 = O(n))
  - drop constants (3n → n, n²/2 → n²), biggest term wins (n² + n → n²)
- **Space:** count only new storage. Variable overwritten → O(1). List/set/dict added to every loop → O(n).
- **Edge cases / traps:**
  - `for j in range(i + 1, n)` → n(n-1)/2 steps (triangle), still O(n²)
  - counting halvings, not the value after halving (16 → 4 halvings, not 8)
  - two loops ≠ automatically O(n²); check if nested and what the inner loop depends on
  - time and space are separate questions: two loops can be O(n²) time but O(1) space
- **Problems I solved:** `00_big_o/complexity_quiz.py` (12/12, after fixing Q3, Q4, Q5, Q6); space quiz (got `doubled` wrong at first: list grows → O(n))
- **Interview line:** "This is O(n²) time because for each element I scan the rest, and O(1) extra space since I only keep two indices. A hash set gets it to O(n) time at the cost of O(n) space."

## Hash tables (sprint: set/dict basics)
Learned: 2027-01-02 · Confidence: 4/5 · Reviews: day 1 ⬜ day 3 ⬜ day 7 ⬜
- **Recognise when:** "seen before?", duplicates, counting/frequency, "find a pair that sums to X" in an unsorted array, or a nested loop whose inner loop is just searching.
- **Core idea (one line):** trade O(n) memory for O(1) lookups, turning O(n²) into O(n).
- **Template code:**
  ```python
  seen = {}                      # or set()
  for i, x in enumerate(nums):
      if target - x in seen:     # check first...
          return [seen[target - x], i]
      seen[x] = i                # ...then store
  ```
- **Complexity:** set/dict lookup and insert O(1) average · Two Sum O(n) time, O(n) space · brute force O(n²) time, O(1) space.
- **Edge cases / traps:**
  - `x in list` is O(n); use a set/dict
  - check before storing so an element doesn't pair with itself (`[3, 3]`, target 6)
  - `range(...)` gives indices; use `nums[j]` for the value (don't `enumerate` a range)
  - `len(set(nums)) < len(nums)` is neat but can't exit early
- **Problems I solved:** LC 217 Contains Duplicate, LC 1 Two Sum (brute + dict)
- **Interview line:** "Brute force checks every pair in O(n²). Instead I walk once and keep a dict of value → index; for each number I check if its complement is already there in O(1), so it's O(n) time and O(n) space."
- **Still to learn (sir's list):** hash functions, chaining, open addressing, load factor and rehashing, LRU cache.

## Two pointers
Learned: 2027-01-02 · Confidence: 2/5 (extra practice: LC 344 at day-1 review) · Reviews: day 1 ⬜ day 3 ⬜ day 7 ⬜
- **Recognise when:** compare/pair from both ends, palindromes, reversing in place, pair-sum in a **sorted** array, need O(1) extra space.
- **Core idea (one line):** L at the start, R at the end, move them inwards based on a comparison; stop when they meet.
- **Template code:**
  ```python
  L, R = 0, len(s) - 1
  while L < R:
      if skip_left:  L += 1
      elif skip_right: R -= 1
      elif mismatch: return False
      else: L += 1; R -= 1
  return True
  ```
- **Complexity:** O(n) time, O(1) space.
- **Edge cases / traps:** empty / all-junk string → True; case (`'Madam'`); non-alphanumerics (`'ab_a'`); one `enumerate` index can't skip each side independently; `while L < R` stops at the middle.
- **Problems I solved:** LC 125 Valid Palindrome (simple + two pointers)
- **Interview line:** "I put one pointer at each end, skip non-alphanumerics on each side independently, and compare lowercase characters moving inwards. O(n) time, O(1) space because I never build a cleaned copy."

## Sliding window
Learned: 2027-01-02 · Confidence: ?/5 · Reviews: day 1 ⬜ day 3 ⬜ day 7 ⬜
- **Recognise when:** contiguous subarray/substring, or order matters ("buy before sell"), plus max/min/longest/shortest/at most K.
- **Core idea (one line):** keep a window [L, R]; R moves forward every step, L only moves when the window stops being useful.
- **Template code:**
  ```python
  best, L = 0, prices[0]
  for x in prices[1:]:
      if x < L: L = x
      else: best = max(best, x - L)
  return best
  ```
- **Complexity:** O(n) time, O(1) space (brute force O(n²)).
- **Edge cases / traps:** `L` must live outside the loop; start `L` at `prices[0]`, not 0; don't peek at `ind + 1` / `ind + 2`; falling prices → 0; single day → 0; empty list crashes.
- **Problems I solved:** LC 121 Best Time to Buy and Sell Stock (brute + sliding window)
- **Interview line:** "I walk once, keeping the cheapest price so far as my buy day. Each day I either find a cheaper buy or check if selling today beats my best profit. O(n) time, O(1) space."
