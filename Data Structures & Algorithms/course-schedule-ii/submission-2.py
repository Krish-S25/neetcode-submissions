class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0] * numCourses
        followup = defaultdict(list)
        for crse,prereq in prerequisites:
            followup[prereq].append(crse)
            indegree[crse]+=1
        
        cq = deque([i for i in range(numCourses) if indegree[i]==0])
        path = []
        while cq :
            cur = cq.popleft()
            path.append(cur)
            
            for nbr in followup[cur]:
                indegree[nbr]-=1
                if indegree[nbr]==0:
                    cq.append(nbr)

            if len(path) == numCourses:
                return path
        return []

