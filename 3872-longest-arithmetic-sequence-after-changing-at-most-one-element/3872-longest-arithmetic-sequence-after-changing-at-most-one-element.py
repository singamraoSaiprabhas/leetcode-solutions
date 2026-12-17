from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n

        # left[i] = length of longest arithmetic subarray ending at i
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # right[i] = length of longest arithmetic subarray starting at i
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        # Baseline: no replacement needed
        ans = max(left)

        for i in range(n):
            # Case 1: Replace nums[i] to extend the subarray ending at i - 1
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Case 2: Replace nums[i] to extend the subarray starting at i + 1
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # Case 3: Replace nums[i] to merge the left and right sides
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                l_len = left[i - 1] if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                r_len = right[i + 1] if (i + 2 < n and nums[i + 2] - nums[i + 1] == d) else 1
                ans = max(ans, l_len + 1 + r_len)

        return ans