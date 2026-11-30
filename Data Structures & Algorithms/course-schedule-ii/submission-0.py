class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # dfs cycle detection - O(v+e) time and space
        prereq= defaultdict(list)
        res=[]
        state= [0] * numCourses

        # visiting = cycle detected
        unvisited, visiting, visited= 0, 1, 2

        # prework - build prereq map
        for course, pre in prerequisites:
            prereq[course].append(pre)
        
        def dfs(course): 
            # if a cycle is detected, return []
            if state[course] == visiting: return False
            if state[course] == visited: return True

            state[course] = visiting

            # dfs on the prereqs
            for pre in prereq[course]: 
                if not dfs(pre): return False

            # remove after dfs iteration 
            state[course]= visited
            res.append(course)
            return True 

        # dfs on all courses
        for course in range(numCourses): 
            if not dfs(course): return []
        
        return res



            


