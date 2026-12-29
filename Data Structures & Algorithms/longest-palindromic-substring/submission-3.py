class Solution:
    def longestPalindrome(self, s: str) -> str:
        """
            ababd
            a
            ab
            b
            a
            ab
        """

        res_details = (0,0)

        def check_pal(i , j):
            nonlocal res_details

            while i >= 0 and j < len(s) and s[i] == s[j]:
                i -= 1
                j += 1

            i += 1
            j -= 1
            if j - i + 1 > res_details[1] - res_details[0] + 1:
                res_details = (i, j)

        for i in range(len(s)):
            check_pal(i,i)
            check_pal(i,i+1)

        return s[res_details[0]:res_details[1] + 1]

        """
            cp, i ,j
            cp,0,0
                -1,1, -> 0,0
            cp,0,1
                s[0] != s[1]
                i = 1
                j = 0
            cp,1,1
                -1,3 -> 0,2
            cp,2,2
                1,3
        """