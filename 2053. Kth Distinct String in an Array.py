from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # Step 1: Count the frequency of every string in arr
        freq = Counter(arr)
        
        # Step 2: Traverse arr in original order to find the kth distinct string
        for s in arr:
            if freq[s] == 1:
                k -= 1
                if k == 0:
                    return s
                    
        # Step 3: Fewer than k distinct strings exist
        return ""
