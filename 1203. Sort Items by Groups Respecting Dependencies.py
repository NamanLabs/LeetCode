from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
                
        item_adj = [[] for _ in range(n)]
        item_deg = [0] * n
        group_adj = [[] for _ in range(m)]
        group_deg = [0] * m
        
        for curr in range(n):
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_deg[curr] += 1
                if group[prev] != group[curr]:
                    group_adj[group[prev]].append(group[curr])
                    group_deg[group[curr]] += 1
                    
        def topo_sort(adj, deg):
            q = deque([i for i, d in enumerate(deg) if d == 0])
            res = []
            while q:
                u = q.popleft()
                res.append(u)
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        q.append(v)
            return res if len(res) == len(deg) else []
            
        item_order = topo_sort(item_adj, item_deg)
        group_order = topo_sort(group_adj, group_deg)
        
        if not item_order or not group_order:
            return []
            
        grouped = defaultdict(list)
        for item in item_order:
            grouped[group[item]].append(item)
            
        ans = []
        for g in group_order:
            ans.extend(grouped[g])
            
        return ans
