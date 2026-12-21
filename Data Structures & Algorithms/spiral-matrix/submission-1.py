class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        if not matrix or not matrix[0]:
            return []

        m = len(matrix)
        n = len(matrix[0])

        top, bottom = 0 , m - 1
        left, right = 0, n - 1

        res = []

        while left <= right and top <= bottom:
            for col in range(left, right + 1):
                res.append(matrix[top][col])
            top += 1

            for row in range(top, bottom + 1):
                res.append(matrix[row][right])
            right -= 1

            if top <= bottom:
                for col in range(right, left - 1, -1):
                    res.append(matrix[bottom][col])
                bottom -= 1
        
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    res.append(matrix[row][left])
                left += 1

        return res
        """
            1 2 3 4
            5 6 7 8
            9 10 11 12

            [1,2,3,4,8,12,11,10,9,5,6,7]
                top,2,bottom 1
                left 1, 1
        """
        """
            1 2 3
            4 5 6
            7 8 9

            start
            res = []
            top, right , bottom, left
            0,2,2,0
            res = [1,2,3,6,9,8,7,4]
            1,1,1,1
            top,1
                res = [1,2,3,6,9,8,7,4,5]
                top += 1 = 2

        """

        """
        1 2 3 
        4 5 6
        7 8 9
        10 11 12

        m = 4, n = 3

        start indices
        top, right, bottom, left
        0, n - 1 = 2, m - 1 = 4, 0

        top 0, 
            1,2,3, top += 1 = 1

        right 2, 
            6,9,12, right -= 1 = 1
        bottom 3, 
            11,10, bottom -= 1 = 2
        left 0
            7,4, left += 1 = 1

        ---
        top, right, bottom, left
        1,1,2,1
        top
            5, top += 1 = 2
        right
            8, right -= 1 = 0
            riht > left - stop

        """