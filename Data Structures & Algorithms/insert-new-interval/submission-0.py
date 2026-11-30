class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # greedy - O(n)
        res= []

        for i in range(len(intervals)):
            # if newInterval ends before current interval starts 
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]
            # if newInterval starts after current interval ends
            elif newInterval[0] > intervals[i][1]: 
                # append current interval to res 
                res.append(intervals[i])
            # intervals overlap 
            else: 
                newInterval[0] = min(newInterval[0], intervals[i][0])
                newInterval[1] = max(newInterval[1], intervals[i][1])
        
        res.append(newInterval)
        return res 
