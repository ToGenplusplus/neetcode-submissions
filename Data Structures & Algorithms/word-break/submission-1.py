class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        """
            s = "neetcode", wordDict = ["neet","code"]

            i = 4, s[i] = c, s[0:i] = neet - in word dict, so we mark dp[4] = True
            now we need to c if code is in word dict
            i = 8, s[4:i] = code - true, mark dp[8] = true

            since dp[8] = true, it is valid - we return dp[8]
            


            we know a subtring of s can only be in dict if # of chars in substring 
            is <= longest word in wordDict - 

        """

        n = len(s)
        word_dict = set(wordDict)
        max_len = max((len(w) for w in wordDict), default=0)

        found = [False] * (n + 1)
        found[0] = True

        for i in range(n + 1):
            for j in range(max(0, i - max_len), i):
                if found[j] and s[j:i] in word_dict:
                    found[i] = True
                    break
                    
        return found[n]
