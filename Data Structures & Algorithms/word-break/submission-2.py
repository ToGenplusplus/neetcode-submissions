class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        longest = max(len(s) for s in wordDict)
        word_dict = set(wordDict)
        valid = [False] * (len(s) + 1)

        valid[0] = True

        for i in range(len(s) + 1):
            for j in range(max(0, i - longest), i):
                if valid[j] and s[j:i] in word_dict:
                    valid[i] = True
                    break

        return valid[len(s)]

        """
            s = "applepenapple", wordDict = ["apple","pen","ape"]
            
            lwd = max(wordDict) = 5

            valid = []
            valid[0] = True
            i, s[i],
            0, a, valid
            1,
                s[0:1] = a - not in word dict
            2,
                s[0:2] = ap - not in word dict
                s[1:2] = p - not in word dict
            3,
                s[0:3] = app - not in word dict
                s[1:3] = pp - not in word dict
                s[2:3] = p - not in word dict
            4,
                s[0:4] = appl - not in word dict
                s[1:4] = ppl - not in word dict
                s[2:4] = pl - not in word dict
                s[3:4] = l - not in word dict
            5,p
                s[0:5] = apple - in word dict - valid[5] = True
            6,e
                6 - lwd = 1, start from index 1 (since we know no subtring of s > lwd can be in word dict)
                
                s[1:6] = pplep - not in word dict 
                ...
            7,n
                s[2:7] = plepe - not in word dict
                ...
            8,a 
                s[3:8] = lepen - not in word dict
                s[4:8] = epen - not in word dict
                s[5:8] = pen - in word dict - 
                    since valid[5] is true and pen is in wor dict
                    valid[8] = True
        """