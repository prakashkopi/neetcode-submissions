class TrieNode: 
    def __init__(self): 
        self.children= {}
        self.word= False

class WordDictionary:
    # DFS (Trie)
    def __init__(self):
        self.root= TrieNode()
        
    # O(n) time for both 
    # O(t+n) space - n= length of string, t= total num of TrieNodes
    def addWord(self, word: str) -> None:
        cur= self.root
        for c in word:
            # if c dne, create a new TrieNode for it
            if c not in cur.children: 
                cur.children[c] = TrieNode() 
            cur = cur.children[c] # move to next letter in word
        cur.word= True # mark end of word
        
    def search(self, word: str) -> bool:
        def dfs(j, root): 
            cur= root

            for i in range(j, len(word)): 
                c= word[i]
                # try all a-z values in place of a .
                if c == ".": 
                    for child in cur.children.values(): 
                        if dfs(i+1, child): return True 
                    return False
                else: 
                    if c not in cur.children: return False
                    cur= cur.children[c]

            return cur.word
    
        return dfs(0, self.root)

        
