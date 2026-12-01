class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Bucket sort - O(n)
        # frequency is the index in the array, number will be placed in that freq
        # so if nums= [1,1,1,2,2,3] then 
        # freq= [0, 3, 2, 1]
        #       0 , 1 , 2 , 3 
        # iterate backwards through freq array and append num to res, once we reach len(res) == k, return
        freq = [[] for _ in range(len(nums) + 1)] # initialize freq array

        # num --> freq
        count= {}
        for num in nums: 
            count[num]= 1 + count.get(num, 0)
        
        # place each num in our array at the correct index 
        for num, cnt in count.items(): 
            freq[cnt].append(num)
        
        # iterate backwards through freq array, return once we have k elements
        res= []
        for i in range(len(freq)-1, 0, -1):
            for num in freq[i]: 
                res.append(num)
                if len(res) == k: 
                    return res
        
        


