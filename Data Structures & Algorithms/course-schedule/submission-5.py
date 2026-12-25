# solution using Kahns algorithm (topological sort)
from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        indegree = [0] * numCourses
        course_graph = [[] for _ in range(numCourses)]

        for course, pre in prerequisites:
            course_graph[course].append(pre)
            indegree[pre]+= 1

        q = deque()
        
        for course in range(numCourses):
            if indegree[course] == 0:
                q.append(course)

        finished = 0
        while q:
            course = q.popleft()
            finished += 1

            for dep in course_graph[course]:
                indegree[dep] -= 1
                if indegree[dep] == 0:
                    q.append(dep)

        return finished == numCourses

