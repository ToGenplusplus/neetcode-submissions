class Solution:
    def countSubstrings(self, s: str) -> int:
        
        def get_substring (left: int, right: int):

            total = 0

            while left >= 0 and right < len(s) and s[left] == s[right]:
                total += 1
                left -= 1
                right += 1
            
            return total

        total = 0

        for i in range(len(s)):

            total += get_substring(i, i)
            total += get_substring(i, i + 1)

        return total

        


        """
            s = "cbc" -> c, b, c, cbc

            c - yes
            cb - nope
            b - yes
            cbc - yes
            c - yes
            s = "cbbc"
            c - yes
            cb - nope
            b - yes
            cbb -nope
            b - yes
            bbc - nope
            s = "cbbcd"

            process i and i
                c,c, total += 1
                b,b t+=1 
                    cbb
                b,b t+=1 
                    bbc
                c,c t+=1 
                    bcd
                d,d - t+=1 
                    cd,none
            proces i and i+1
            c,b
            b,b t+=1 
                cbbc t+=1 
                nonecbbcd
            b,c
            cd
            d,ennd
            


        """