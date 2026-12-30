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
Learned: 2026-12-30 · Confidence: 3/5 · Reviews: day 1 ⬜ day 3 ⬜ day 7 ⬜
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
