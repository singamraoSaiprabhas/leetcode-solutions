class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark ranges illuminated by existing working bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        curr_lit = 0
        covered_until = -1

        # Greedily illuminate remaining dark positions
        for i in range(n):
            curr_lit += diff[i]
            if curr_lit == 0 and i > covered_until:
                ans += 1
                covered_until = i + 2  # Placing bulb at min(n - 1, i + 1) covers up to i + 2

        return ans