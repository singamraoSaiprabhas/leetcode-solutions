class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        total_cost = C[n]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            p_i, c_i = P[i], C[i]
            for j in range(i):
                curr = dp[j] + p_i * (c_i - C[j]) + k * (total_cost - C[j])
                if curr < dp[i]:
                    dp[i] = curr

        return dp[n]