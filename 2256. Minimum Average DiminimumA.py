class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0
        
        min_diff = float('inf')
        best_index = 0
        
        for i in range(n):
            left_sum += nums[i]
            right_sum = total_sum - left_sum
            
            left_avg = left_sum // (i + 1)
            # Handle the last index where the right side has 0 elements
            right_avg = 0 if i == n - 1 else right_sum // (n - i - 1)
            
            diff = abs(left_avg - right_avg)
            
            # Strictly '<' ensures we keep the smallest index on ties
            if diff < min_diff:
                min_diff = diff
                best_index = i
                
        return best_index
