from collections import defaultdict, deque
from typing import List

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        # Step 1: Build Adjacency List
        adj = defaultdict(list)
        for i, edge in enumerate(equations):
            multiplier = values[i]
            adj[edge[0]].append((edge[1], multiplier))
            adj[edge[1]].append((edge[0], 1.0 / multiplier))
        
        results = []
        for start, end in queries:
            if start not in adj or end not in adj:
                results.append(-1.0)
                continue
            
            if start == end:
                results.append(1.0)
                continue

            Q = deque([(start, 1.0)])
            Visited = {start}
            found = False
            
            while Q:
                node, current_product = Q.popleft()
                if node == end:
                    results.append(current_product)
                    found = True
                    break
                
                for nbr, weight in adj[node]:
                    if nbr not in Visited:
                        Visited.add(nbr)
                        Q.append((nbr, current_product * weight))

            if not found:
                results.append(-1.0)
                
        return results