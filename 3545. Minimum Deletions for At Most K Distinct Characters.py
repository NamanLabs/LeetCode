from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Count the frequency of each character
        freq = sorted(Counter(s).values())
        
        # If distinct characters are already <= k, no deletions needed
        if len(freq) <= k:
            return 0
            
        # Sum the frequencies of the least frequent characters to remove
        return sum(freq[:len(freq) - k])
