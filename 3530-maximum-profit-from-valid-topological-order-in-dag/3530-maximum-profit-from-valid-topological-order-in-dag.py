class Solution:

  def maxProfit(
      self, n: int, edges: List[List[int]], score: List[int]
  ) -> int:
    # Fast path: with no dependencies, assign larger scores to later positions
    if not edges:
      return sum(s * pos for pos, s in enumerate(sorted(score), 1))

    # pre[v] stores the bitmask of all direct prerequisites u for edge u -> v
    pre = [0] * n
    for u, v in edges:
      pre[v] |= 1 << u

    size = 1 << n
    full = size - 1
    dp = [-1] * size  # -1 marks unreachable masks (all scores are >= 1)
    dp[0] = 0

    for mask in range(full):
      cur = dp[mask]
      if cur == -1:
        continue

      pos = mask.bit_count() + 1
      rem = full ^ mask  # Bits representing nodes not yet placed

      while rem:
        bit = rem & -rem  # Isolate lowest unset bit
        rem ^= bit
        i = bit.bit_length() - 1

        # All prerequisites of node i must already be in mask
        if (mask & pre[i]) == pre[i]:
          nxt = mask | bit
          val = cur + score[i] * pos
          if val > dp[nxt]:
            dp[nxt] = val

    return dp[full]