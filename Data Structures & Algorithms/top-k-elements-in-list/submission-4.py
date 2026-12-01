class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Min heap - O(nlogk) time and O(n+k) space
        # n - length of array, k - number of top frequent elements
    
        # Count freq of each num in our count hashmap
        # num --> freq
        count= {}
        for num in nums: 
            count[num] = 1 + count.get(num, 0)
        
        # push (freq, num) as a tuple onto the min heap
        # lowest freq numbers will always be at the top 
        heap= []
        for num in count.keys(): 
            heapq.heappush(heap, (count[num], num))
            # remove least freq elements whenever heap exceeds size k
            if len(heap) > k: 
                heapq.heappop(heap)
    
        # add top k elements from our heap 
        res= []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res



