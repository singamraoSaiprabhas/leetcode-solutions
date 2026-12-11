class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False

        m = len(t)
        p0 = -1  # Earliest index in t matching prefix of s with 0 replacements
        p1 = -1  # Earliest index in t matching prefix of s with <= 1 replacement

        for c in s:
            # Option 1: replace c with the next character after p0
            limit = min(m, p0 + 1)

            # Option 2: match c normally after p1, stopping early at limit
            p1 += 1
            while p1 < limit and t[p1] != c:
                p1 += 1

            if p1 == m:
                return False

            # Advance p0 to the next exact match of c in t
            if p0 < m:
                p0 += 1
                while p0 < m and t[p0] != c:
                    p0 += 1

        return True