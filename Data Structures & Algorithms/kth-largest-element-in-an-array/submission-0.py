class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # min heap with at most k elements, no sorting required - O(klogn)
        # bucket sort algorithm - O(n)
        minHeap= []
        for num in nums: 
            heapq.heappush(minHeap, num)
            # once we exceed k elements, pop from min heap
            if len(minHeap) > k:
                heapq.heappop(minHeap)
        
        # once we get through all nums, the kth largest will be at the top of the heap since we are popping off every time we exceed k 
        return minHeap[0]


        