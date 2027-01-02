"""
LC 217 Contains Duplicate (warm-up)
https://leetcode.com/problems/contains-duplicate/

Return True if any value appears at least twice in nums, else False.

Run:  python3 data_structures/02_hash_tables/contains_duplicate.py
"""


def contains_duplicate(nums):
    seen= set(nums)
    if len(seen) < len(nums):
        return True

    return False


# Time:  O(n)   <- fill in
# Space: O(n)   <- fill in


TESTS = [
    ([1, 2, 3, 1], True),
    ([1, 2, 3, 4], False),
    ([], False),
    ([7], False),
    ([-1, -1], True),
    ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
]

if __name__ == "__main__":
    passed = 0
    for nums, expected in TESTS:
        got = contains_duplicate(list(nums))
        ok = got == expected
        passed += ok
        print(f"{'✅' if ok else '❌'} contains_duplicate({nums}) = {got}, expected {expected}")
    print(f"\n{passed}/{len(TESTS)} passed")
