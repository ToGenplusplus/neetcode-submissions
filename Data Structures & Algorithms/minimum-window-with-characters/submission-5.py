from collections import Counter, defaultdict

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
            s = "OUZODYXAZV", t = "XYZ"

            t_counts = x1,y1,z1
            i,s[i], in t?, match
            0, o, no,0
            1, u, no,0
            2, z, yes, z+=1 = z1
                s_counts[z] = t_counts[z], we found a match, match += 1
            3,o,no,1
            4,d,no,1
            5,Y,yes,1
                y0 -> y1
                s_counts[y] = t_counts[y], match += 1
            6,X,yes,2
                x0 -> x1
                s_counts[x] = t_counts[x], match += 1

                match = 3 = # of chars in t_counts
                so we have a valid subtring:
                OUZODYX
                since we are looking for the minimum, we will decrease from left until invalid
                UZODYX
                ZODYX
                ODYX
                    - no longer valid s_counts[z] = 0 < t_counts[z]
                new min in ZODYX
            left, right, s[right], in t? match, res
            3,7,A, no, 2, ZODYX
            3,8,Z, yes, 2, ZODYX
                z0 -> z1
                s_counts[z] = t_counts[z], we found a match, match += 1
                match = 3 = # of chars in t_counts
                so we have a valid subtring:
                ODYXAZ

                left ++ : DYXAZ
                left ++: YXAZ 
                left ++: XAZ - invalid

                len(YXAZ) < len(ZODYX) - YXAZ is new res
            6,9,V,no,2,YXAZ
        """

        if len(t) > len(s):
            return ""

        t_counts = Counter(t)
        s_counts = defaultdict(int)

        match = len(t_counts)

        left = 0

        res = (len(s) + 1, 0, len(s))

        for right in range(len(s)):

            if s[right] in t_counts:
                char = s[right]
                s_counts[char] += 1
                if s_counts[char] == t_counts[char]:
                    match -= 1

                while match == 0:
                    length = right - left + 1
                    if length < res[0]:
                        res = (length, left, right + 1)

                    if s[left] in t_counts:
                        char = s[left]
                        s_counts[char] -= 1

                        if s_counts[char] < t_counts[char]:
                            match += 1

                    left += 1

        return s[res[1]: res[2]] if res[0] != len(s) + 1 else ""
                    
        """
            s="aaaaabbbbbcdd"
            t="abcdd"

            aaaaa
            s =a5, t=a1, match should be 1
            bbbbb
            s=b5, t= b1, match should be 2
            cdd
            s=c1d2, t=c1d2, match should be 5

            left, right, s[right], in t_counts, match
            0,0,a,yes,5
                a0 -> a1
                s[a] = t[a], match -= 1 = 4
            0,1,a,yes

        """
