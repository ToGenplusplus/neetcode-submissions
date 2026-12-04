from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        course_graph = defaultdict(list)

        for course, pre in prerequisites:
            course_graph[course].append(pre)

        visiting = set()
        visited = set()

        def dfs(course:int) -> bool:
            if course in visiting:
                return False
            if course in visited:
                return True

            visiting.add(course)
            for pre in course_graph[course]:
                if not dfs(pre):
                    return False

            visiting.remove(course)
            visited.add(course)
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True
        





        """
            numCourses = 3, prerequisites = [[0,1],[1,0],[1,2]]
            -> false

            0 -> 1
            1 -> 0,2
            2 -> []

            0 (False)
                0 not in visiting and 0 not visited
                traverse 0 pre reqs
                1
                    1 not in visiting and no visited
                    traverse 1's pre reqs
                    0
                        0 is in visiting - cycle  - return False     

            -> false, since we cant take course 0 due to a cyle

            numCourses = 3, prerequisites = [[0,1],[1,2]]

            0 -> 1
            1 -> 2
            2 -> []

            0 - True
                0 visiting - false, visited - false
                visiting = true
                1
                    visiting - false, visited - false
                    visiting = true
                    2
                        visiting false, visited - false - no children
                    visiting false, visited = True
                




        """