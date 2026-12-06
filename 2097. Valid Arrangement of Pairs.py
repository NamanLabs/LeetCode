from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)
        
        # 1. Build directed graph and record in/out degrees
        for u, v in pairs:
            graph[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1
            
        # 2. Identify the starting node
        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break
                
        # 3. Iterative Hierholzer's Algorithm
        stack = [start_node]
        path = []
        
        while stack:
            curr = stack[-1]
            if graph[curr]:
                nxt = graph[curr].pop()
                stack.append(nxt)
            else:
                path.append(stack.pop())
                
        # 4. Reverse post-order path and convert vertices back into edge pairs
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
