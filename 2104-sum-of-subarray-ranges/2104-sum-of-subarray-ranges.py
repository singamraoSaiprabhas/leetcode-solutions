class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        
        # 1. Sum of subarray minimums (monotonically increasing stack)
        min_sum = 0
        stack = []
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] >= nums[right]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                min_sum += nums[mid] * (mid - left) * (right - mid)
            stack.append(right)
            
        # 2. Sum of subarray maximums (monotonically decreasing stack)
        max_sum = 0
        stack = []
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] <= nums[right]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                max_sum += nums[mid] * (mid - left) * (right - mid)
            stack.append(right)
            
        return max_sum - min_sum