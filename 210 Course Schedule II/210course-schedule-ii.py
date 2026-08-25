class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for courses, prerequisite in prerequisites:
            graph[prerequisite].append(courses)
            indegree[courses] += 1
       
        q = deque([])
        for i in range(len(indegree)):
            if indegree[i] == 0:
                q.append(i)
        res = []

        while q:
            course = q.popleft()
            res.append(course)

            for neighbours in graph[course]:
                indegree[neighbours] -= 1

                if indegree[neighbours] == 0:
                    q.append(neighbours)
        
        if len(res) != numCourses:
            return []
        
        return res