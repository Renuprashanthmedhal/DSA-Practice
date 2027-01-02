"""
LC 125 Valid Palindrome
https://leetcode.com/problems/valid-palindrome/

Lowercase everything, ignore anything that isn't a letter or digit,
then check if it reads the same forwards and backwards.

Helpers: c.isalnum() -> True for letters/digits, c.lower() -> lowercase

Run:  python3 data_structures/01_arrays/valid_palindrome.py
"""

def removeNonAlpha(st):
    temp=""
    for x in st:
        if x.isalnum():
            temp+=x
    return temp

def is_palindrome_simple(s):
    newStr = s[::-1]

    if removeNonAlpha(s.lower())==removeNonAlpha(newStr.lower()):
        return True
    else:
        return False


def is_palindrome(s):
    L, R = 0, len(s)-1
    while L<R:
        if not s[L].isalnum():
            L+=1
        elif not s[R].isalnum():
            R-=1
        elif s[L].lower() != s[R].lower():
            return False
        else:
            L+=1
            R-=1
        
    return True



# Simple version      -> Time: O(n)  Space: O(n)
# Two-pointer version -> Time: O(n)  Space: O(1)


TESTS = [
    ("A man, a plan, a canal: Panama", True),
    ("race a car", False),
    (" ", True),
    ("", True),
    ("0P", False),
    ("ab_a", True),
    ("Madam", True),
    (".,", True),
]

if __name__ == "__main__":
    passed, total = 0, 0
    for fn in (is_palindrome_simple, is_palindrome):
        print(f"--- {fn.__name__}")
        for s, expected in TESTS:
            got = fn(s)
            ok = got == expected
            passed += ok
            total += 1
            print(f"{'✅' if ok else '❌'} {fn.__name__}({s!r}) = {got}, expected {expected}")
    print(f"\n{passed}/{total} passed")
