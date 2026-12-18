class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        
        pref_n = [0] * (n + 1)
        pref_c = [0] * (n + 1)
        for i in range(n):
            pref_n[i + 1] = pref_n[i] + nums[i]
            pref_c[i + 1] = pref_c[i] + cost[i]
            
        total_c = pref_c[n]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for r in range(1, n + 1):
            pn_r = pref_n[r]
            pc_r = pref_c[r]
            for l in range(r):
                pc_l = pref_c[l]
                current_cost = (
                    dp[l]
                    + pn_r * (pc_r - pc_l)
                    + k * (total_c - pc_l)
                )
                if current_cost < dp[r]:
                    dp[r] = current_cost
                    
        return dp[n]
