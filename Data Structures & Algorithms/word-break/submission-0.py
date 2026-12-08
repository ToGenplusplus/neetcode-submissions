class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        n = len(s)
        word_dict = set(wordDict)
        max_len = max((len(w) for w in wordDict), default=0)

        dp = [False] * (n + 1)
        dp[0] = True

        for i in range(1, n+1):
            for j in range(max(0, i - max_len),i):
                if dp[j] and s[j:i] in word_dict:
                    dp[i] = True
                    break

        return dp[n]


        """
            essentialy the optimal approach is to:

                iterate through s from i(1, n + 1):
                    find a j such that dp[j] is True and s[j:i] in in word_dict_set
            ex:
            "neetcode", wordDict = ["neet","code"]
            len(s) = 8
            max_len = 4
            dp[0] = True - default
            dp[1]
                i , j
                1,0, s[j:i] = n, n not in word_dict, = False
            dp[2]
                i,j, s[j:i], in word_dict?
                2,0, ne, no
                2,1, e, no
                    False
            dp[3]
                i,j, s[j:i], in word_dict?
                3,0,nee, no               
                3,1,ee, no               
                3,2,e, no
                False
            dp[4]               
                i,j, s[j:i], in word_dict?
                4,0, neet, yes - found a valid word, True
                break, no need to check smaller
            dp[5]
                i,j, s[j:i], in word_dict?
                we skip checking s[0:5] because the largest word in word_dict is only 4, any substring in s > 4 is invalid
                we check this by iterating from max(0, i - max_len), i
                5,1
            
        """

