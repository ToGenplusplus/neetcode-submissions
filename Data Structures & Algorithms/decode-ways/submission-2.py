class Solution:
    def numDecodings(self, s: str) -> int:
        """
            s = 1012

            i, s[i], operation,result = num_ways[i],num_ways_arr = []
            0, 1, 1, [1]
                1 -> A, num_ways[0] = 1,
            1,0,1,[1,1]
                s[i] = 0, invalid
                s[i -1: i + 1] = s[0:2]= 10 
                valid, 
                num_ways[1] = 1 + num_ways[i - 2] = 1 + 0 = 1
            2,1,1
                s[i] = 1, valid, num_ways[2] += 1 = 1


                s[i -1: i + 1] = 
                s[1:3] = 01, invalid 
                num_ways[2] = 1
            3,2,2
                s[3] = 2, valid, num_ways[3] += 1 = 1
                s[i -1: i + 1] = 12, valid (L), 
                num_ways[3] += 1 = 2
        """

        num_dec_2 = 1
        num_dec_1 = 1 if s[0] != "0" else 0
        for i in range(1, len(s)):
            curr = 0
            if s[i] != "0":
                curr += num_dec_1

            if 10 <= int(s[i-1:i+1]) <= 26:
                curr += num_dec_2

            num_dec_2 , num_dec_1 = num_dec_1, curr

        return num_dec_1