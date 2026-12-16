class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        heights += [0]
        stack = []

        res = 0

        for i in range(len(heights)):

            while stack and heights[i] < heights[stack[-1]]:
                idx = stack.pop()
                l = heights[idx]
                w = i - stack[-1] - 1 if stack else i
                a = l * w
                res = max(res, a)

            stack.append(i)

        return res
        """
            heights = [4,2,2,4]

            i, stack, heights[i], operation, maxArea
            0, [], 4,0
                stack is empty, add i to stack
            1, [0],2,0
                2 < s[h[-1]],
                pop 0 from stack
                length is h[0] = 4
                stack is now empty so width = i = 1, A = 4 * 1 = 4
                max Area = 4, add index 1 to stack
            2, [1], 2, 4
                2 = s[h[-1]], 
                add index 2 to stack
            3, [1,2],4,4

                4 > s[h[-1]]
                add index 3 to stack
            stack now has entries we need to calculate area for, so we will add 0 to heights

            4, [1,2,3],0,4
                0 < s[h[-1]]
                pop 3 from stack, s = [1,2] l = h[3] = 4
                since stack is not empty, w = i - s[-1] = 4 - 2 - 1 = 1 , a = 4 * 1 = 4,
                0 < s[h[-1]]
                pop 2 from stack, s = [1,] l = h[2] = 2
                since stack is not empty, w = i - s[-1] = 4 - 1 - 1 = 2 , a = 2 * 2 = 4,
                0 < s[h[-1]]
                pop 1 from stack, s = [] l = h[1] = 2
                s is empty so, w = i = 4
                a = l * w = 2 * 4 = 8
                8 > max (4), max = 8
            return 8
        """