from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if not s or k > len(s):
            return 0

        counts = defaultdict(int)

        max_count = left = 0
        
        for right in range(len(s)):
            counts[s[right]] += 1
            max_count = max(max_count, counts[s[right]])
            length = right - left + 1

            if length - max_count > k:
                counts[s[left]] -=1
                left += 1

        return len(s) - left
        """     
            s = "XYYXYX", k = 2 -> 4
            right increases by one on each iteration
            compare lenght of string with the highest char frequency in window
            if difference is < k - valid
            else
                decrement frequency of char at left of window
                increment left window by 1

            right | s[left: right+1] , left ,max_count,operation, result
            0,X, 0
                length = 1, max
                length - max_count = 1 - 1 = 0 < k(2)
            1,XY,0
                length = 2, max_count = 1
                length - max_count = 2 - 1 = 1 < 2
            2, XYY,0
                length = 3, max_count = 2
                length - max_count = 3 - 2 = 1 < 2
            3,XYYX,0
                length = 4, max_count = 2
                length - max_count = 4- 2 = 2 <= 2
            4,XYYXY,0
                length = 5, max_count = 3
                length - max_count = 5- 3 = 2 <= 2
            5,XYYXYX,0
                length = 6, max_count = 3
                length - max_count = 6 - 3 = 3 > 2
                invalid
                    reduce count at s[left] -= 1
                    left += 1 = 1
            6,1
            6 is out of bounds, final answer is len(s) - left

            XYXX k=3
            
        """