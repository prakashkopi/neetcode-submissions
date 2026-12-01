class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # use array of size 26 to count freq of each char in string 
        # this array is the key in the hashmap to group the strings 
        # O(m x n) time and space
        
        res= defaultdict(list)
        for s in strs: 
            count= [0] * 26
            # count freq of each char in the string
            # all strings with same character frequencies will be appended to the same list (because hashmap key will be the same)
            for c in s: 
                count[ord(c) - ord('a')] += 1
            # return a tuple because hashmap keys must be immutable
            res[tuple(count)].append(s)

        # return all values in the hashmap
        return list(res.values())


