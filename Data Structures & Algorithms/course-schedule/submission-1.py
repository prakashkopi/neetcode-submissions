class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # dfs - cycle detection
        prereq = defaultdict(list) # course --> [prerequisites]
        visit= set() # track which nodes we visited, remove after each dfs traversal

        # prework - build prereq map 
        for course, pre in prerequisites:
            prereq[course].append(pre)

        def dfs(course): 
            # if we detect a cycle, return false
            if course in visit: return False

            # if no prereqs left, return True 
            # if prereq[course] == []: return True 
            if not prereq[course]: return True 
            
            # visit course and dfs on its prerequisites
            visit.add(course)
            for pre in prereq[course]: 
                if not dfs(pre): return False

            # reset after current dfs iteration so future
            # iterations don't detect a false cycle
            visit.remove(course)
            prereq[course]= []
            return True

        # dfs on all courses
        for course in range(numCourses):
            if not dfs(course): return False
        
        return True 






