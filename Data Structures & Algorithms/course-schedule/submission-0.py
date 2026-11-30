class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereqs= defaultdict(list) # course --> prereq
        # prereqs= {i: [] for i in range(numCourses)}
        visit= set() 

        # pre work - create prereqs dict 
        for course, prereq in prerequisites: 
            prereqs[course].append(prereq)

        # store all courses along the current dfs path 
        def dfs(course): 
            # if we already saw this course, cycle delected - return F
            if course in visit: return False
            # if we have completed all courses, return T 
            if prereqs[course] == []: return True 

            visit.add(course)
            for prereq in prereqs[course]: 
                if not dfs(prereq): return False
            
            visit.remove(course)
            prereqs[course]= []
            return True 
        
        # call dfs on the courses
        for course in range(numCourses): 
            if not dfs(course): return False
        
        return True 
    


        