"""
Big-O practice: predict, then run.

1. Read each snippet below and dry-run it by hand.
2. Fill in YOUR_ANSWERS: how many times the marked line runs, and the Big-O.
3. Run:  python3 00_big_o/complexity_quiz.py

The checker counts the operations by actually running the code, and works out
the Big-O by doubling n and watching how the count grows:
  count stays the same     -> O(1)
  count goes up by ~1      -> O(log n)
  count doubles            -> O(n)
  count becomes 4x         -> O(n^2)
Answers are only revealed for questions you have attempted.
"""

# Fill these in. count = an integer, big_o = one of "O(1)", "O(log n)", "O(n)", "O(n^2)"
YOUR_ANSWERS = {
    "q1": {"count": 1, "big_o": "O(1)"},  # first_item,     n = 4
    "q2": {"count": 4, "big_o": "O(n)"},  # print_all,      n = 4
    "q3": {"count": 6, "big_o": "O(n^2)"},  # has_duplicate,  n = 4 (no duplicates)
    "q4": {"count": 8, "big_o": "O(n)"},  # two_loops,      n = 4
    "q5": {"count": 4, "big_o": "O(log n)"},  # halving,        n = 16
    "q6": {"count": 12, "big_o": "O(n)"},  # three_per_item, n = 4
}


# Each snippet returns how many times the line marked  # <-- COUNT  ran.

def first_item(n):
    """
    def first_item(arr):
        return arr[0]            # <-- COUNT
    """
    arr = list(range(n))
    ops = 0
    ops += 1
    _ = arr[0]
    return ops


def print_all(n):
    """
    def print_all(arr):
        for x in arr:
            print(x)             # <-- COUNT
    """
    ops = 0
    for _ in range(n):
        ops += 1
    return ops


def has_duplicate(n):
    """
    def has_duplicate(phones):   # assume no duplicates (worst case)
        n = len(phones)
        for i in range(n):
            for j in range(i + 1, n):
                if phones[i] == phones[j]:   # <-- COUNT
                    return True
        return False
    """
    phones = list(range(n))
    ops = 0
    for i in range(n):
        for j in range(i + 1, n):
            ops += 1
            if phones[i] == phones[j]:
                return ops
    return ops


def two_loops(n):
    """
    def two_loops(arr):
        for x in arr:
            print(x)             # <-- COUNT
        for x in arr:
            print(x * 2)         # <-- COUNT
    """
    ops = 0
    for _ in range(n):
        ops += 1
    for _ in range(n):
        ops += 1
    return ops


def halving(n):
    """
    def halving(n):
        while n > 1:
            n = n // 2           # <-- COUNT
    """
    ops = 0
    while n > 1:
        n = n // 2
        ops += 1
    return ops


def three_per_item(n):
    """
    def three_per_item(arr):
        for x in arr:
            for k in range(3):
                print(x, k)      # <-- COUNT
    """
    ops = 0
    for _ in range(n):
        for _ in range(3):
            ops += 1
    return ops


QUESTIONS = {
    "q1": (first_item, 4),
    "q2": (print_all, 4),
    "q3": (has_duplicate, 4),
    "q4": (two_loops, 4),
    "q5": (halving, 16),
    "q6": (three_per_item, 4),
}


def measure_big_o(fn):
    small, big = fn(1024), fn(2048)
    if big == small:
        return "O(1)"
    if big - small <= 2:
        return "O(log n)"
    ratio = big / small
    if ratio < 3:
        return "O(n)"
    return "O(n^2)"


def normalise(big_o):
    s = str(big_o).lower().replace(" ", "").replace("²", "^2").replace("**", "^")
    return {"o(1)": "O(1)", "o(logn)": "O(log n)", "o(n)": "O(n)", "o(n^2)": "O(n^2)", "o(n*n)": "O(n^2)"}.get(s, big_o)


def main():
    score, attempted = 0, 0
    print(f"{'Q':<4}{'snippet':<16}{'n':>4}   {'count':<26}{'Big-O'}")
    print("-" * 78)
    for q, (fn, n) in QUESTIONS.items():
        mine = YOUR_ANSWERS[q]
        cells = []

        if mine["count"] is None:
            cells.append("⬜ not answered")
        else:
            attempted += 1
            actual = fn(n)
            ok = mine["count"] == actual
            score += ok
            cells.append(f"✅ {actual}" if ok else f"❌ you {mine['count']}, actual {actual}")

        if mine["big_o"] is None:
            cells.append("⬜ not answered")
        else:
            attempted += 1
            actual = measure_big_o(fn)
            ok = normalise(mine["big_o"]) == actual
            score += ok
            cells.append(f"✅ {actual}" if ok else f"❌ you {mine['big_o']}, actual {actual}")

        print(f"{q:<4}{fn.__name__:<16}{n:>4}   {cells[0]:<26}{cells[1]}")

    print("-" * 78)
    print(f"Score: {score}/{attempted} attempted (12 total)")


if __name__ == "__main__":
    main()
