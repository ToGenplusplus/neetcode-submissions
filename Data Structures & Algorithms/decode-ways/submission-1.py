class Solution:
    def numDecodings(self, s: str) -> int:
        
        if not s:
            return 0

        prev2 = 1
        prev1 = 1 if s[0] != "0" else 0

        for i in range(1,len(s)):
            curr = 0

            if s[i] != "0":
                curr += prev1

            if 10 <= int(s[i - 1: i +1]) <= 26:
                curr += prev2

            prev1, prev2 = curr, prev1


        return prev1
        """
            s = 226
            i, prev1, prev2,
            1,1,1
                2 and 22
                dp[1] = dp[-1] = 1 + 1 = 2
            2,2,1
                6 and 26
                dp[2] = 0 + dp[1] + dp[0] = 0 + 2 + 1 = 3
            




            given

        
            return
                number of ways to decode s - dp, greedy?

            examples
                "1012" -> "JAB" or "JL" -> 2

                1 -> 1
                0 -> 1
                1 -> 1
                2 -> 2
                "10120" -> 10,1,20 -> "JAT" -> 1
                "10122" -> 2



                i | s[i] , is 0
                0 , 1, False,
                    decode at least 1 way

                1, 0, True
                    not valid 1 digit since its 0
                    s[i - 1: i+1] = 10 - valid 2 digit
                    decode 1 way
                2, 1, False
                    valid 1 digit, dedodable +=1 = 1
                    01 not valid
                3,2,False
                    valid 1 digit, decodable += 1
                    12 valid 2 digit, decodable += 2
                4,0,True
                    not valid 1 digit
                    20 is valid 2 digit, decodable += 1


        """
                    # i > 0 and s[i - 2: i] is valid