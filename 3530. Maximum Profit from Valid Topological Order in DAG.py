class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        full_mask = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(full_mask):
            curr_profit = dp[mask]
            if curr_profit == -1:
                continue

            pos = mask.bit_count() + 1
            for i in range(n):
                bit = 1 << i
                if not (mask & bit) and (mask & need[i]) == need[i]:
                    new_mask = mask | bit
                    new_profit = curr_profit + score[i] * pos
                    if new_profit > dp[new_mask]:
                        dp[new_mask] = new_profit

        return dp[full_mask]
