class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = {}
        for old, new in mappings:
            if old not in allowed:
                allowed[old] = set()
            allowed[old].add(new)
            
        n = len(s)
        m = len(sub)
        
        for i in range(n - m + 1):
            is_match = True
            for j in range(m):
                if s[i + j] != sub[j]:
                    if sub[j] not in allowed or s[i + j] not in allowed[sub[j]]:
                        is_match = False
                        break
            if is_match:
                return True
                
        return False
