class Solution:
    def longestPalindrome(self, s: str) -> str:
        """
            s is either even or odd

            odd:
                "ababd" 
                    len = 5, middle at 2

                i = 0
                    a
                    ab - nope, return a len(a) = 1
                1
                    b
                    aba


                iterate through each char in s
                compare char with itself - odd
                compare char with next char to right - even

                expand outward until index out of bounds or char at index dont match
                    left -=1
                    right += 1
        """
        def check_palindrome(left:int, right:int) -> [int,int]:

            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            
            return [left + 1, right - 1]

        res = (0,0)
        
        for i in range(len(s)):

            #odd
            curr_left, curr_right = check_palindrome(i, i)
            if curr_right - curr_left > res[1] - res[0]:
                res = (curr_left, curr_right)
                
            #even
            curr_left, curr_right = check_palindrome(i, i + 1)
            if curr_right - curr_left > res[1] - res[0]:
                res = (curr_left, curr_right)

        return s[res[0] : res[1] + 1]