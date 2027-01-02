"""
LC 1 Two Sum
https://leetcode.com/problems/two-sum/

Return the indices of the two numbers in nums that add up to target.
Exactly one answer exists. You may not use the same element twice.

Run:  python3 data_structures/02_hash_tables/two_sum.py
"""


def two_sum_brute(nums, target):
    for firInd, x in enumerate(nums):
        for j in range(firInd+1, len(nums)):
            if x+nums[j] == target:
                return [firInd,j ]


def two_sum(nums, target):
    hashMap = {}
    for ind, x in enumerate(nums):
        valueNeeded = target - x
        if valueNeeded in hashMap:
            return [ind, hashMap[valueNeeded]]
        else:
            hashMap[x] = ind
    



# Brute force  -> Time: O(n^2)  Space: O(1)
# Dict version -> Time: O(n)  Space: O(n)


TESTS = [
    ([2, 7, 11, 15], 9, [0, 1]),
    ([3, 2, 4], 6, [1, 2]),
    ([3, 3], 6, [0, 1]),
    ([-3, 4, 3, 90], 0, [0, 2]),
    ([1, 5, 9, 2], 11, [2, 3]),
]

if __name__ == "__main__":
    passed, total = 0, 0
    for fn in (two_sum_brute, two_sum):
        print(f"--- {fn.__name__}")
        for nums, target, expected in TESTS:
            got = fn(list(nums), target)
            ok = got is not None and sorted(got) == expected
            passed += ok
            total += 1
            print(f"{'✅' if ok else '❌'} {fn.__name__}({nums}, {target}) = {got}, expected {expected}")
    print(f"\n{passed}/{total} passed")
