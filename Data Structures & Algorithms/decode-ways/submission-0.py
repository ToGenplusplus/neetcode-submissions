class Solution:
    def numDecodings(self, s: str) -> int:

        if s[0] == "0":
            return 0

        prev1 = 1
        prev2 = 1

        for i in range(1, len(s)):
            curr = 0

            if s[i] != "0":
                curr += prev1

            if 10 <= int(s[i-1: i + 1]) <= 26:
                curr += prev2

            prev2, prev1 = prev1, curr

        return prev1
        """
        s="33127"

        i | s[i] | prev1 | prev2
        1 | 3 | 1 | 1  
            valid = 0
            3 != 0, valid += 1
            33 not valid, prev1 = 1, prev 2 = prev 1 = 1

        2 | 1 | 1, 1
            v = 0
            1 != 0, v+= prev1 = 1
            31 not valid, prev1 = 1, prev2 = 1

        3 | 2 | 1, 1
            2 != 0, v+= prev1 = 1
            12 is valid v+= prev 2 = 2
            prev2 = 1, prev1 = 2
        4 | 7, 2, 1
            7 != 0, v+= prev 1 = 2
            27 not valid,
            prev2 = 2, prev1 = 2

        return prev1\
        """