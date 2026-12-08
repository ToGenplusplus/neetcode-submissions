class Solution:
    def longestPalindrome(self, s: str) -> str:

        if not s:
            return ""

        n = len(s)
        res = (0,0)

        def find_palindrome(i:int, j:int):
            nonlocal res

            while 0 <= i < n and 0 <= j < n and s[i] == s[j]:
                i -= 1
                j += 1

            i+=1
            j-=1

            if j - i > res[1] - res[0]:
                res = (i, j)

        for i in range(n):
            find_palindrome(i,i)
            find_palindrome(i,i+1)

        return s[res[0]:res[1] + 1]
        """
            s = "ababd"
            n = len(s) is either even or odd
            n is odd, there is one middle
            n is even there is two middle

            approach
                iterate through s, on each iteration check 1 char and 2 chars
                expand while chars are the same
                if chars are not the same, break, update the global longest with the calculated length

        """

