from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @cache
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # s1 is behind or tied and starts with a digit: try 1 to 3 digit lengths
            if i < n1 and s1[i].isdigit() and diff <= 0:
                val = 0
                for k in range(i, min(i + 3, n1)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dp(k + 1, j, diff + val):
                        return True
                return False

            # s2 is behind or tied and starts with a digit: try 1 to 3 digit lengths
            if j < n2 and s2[j].isdigit() and diff >= 0:
                val = 0
                for k in range(j, min(j + 3, n2)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dp(i, k + 1, diff - val):
                        return True
                return False

            # Both strings are aligned and pointing to letters: must match directly
            if diff == 0:
                if i < n1 and j < n2 and s1[i] == s2[j]:
                    return dp(i + 1, j + 1, 0)
                return False

            # s1 is behind and pointing to a letter: consume 1 wildcard slot from s2
            if diff < 0:
                return i < n1 and dp(i + 1, j, diff + 1)

            # s2 is behind and pointing to a letter: consume 1 wildcard slot from s1
            return j < n2 and dp(i, j + 1, diff - 1)

        return dp(0, 0, 0)