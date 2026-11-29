class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        if not heights or not heights[0]:
            return []

        rows = len(heights)
        cols = len (heights[0])

        pacific = set()
        atlantic = set()

        directions = [(-1,0), (1,0), (0,1), (0, -1)]

        def dfs(row, col, from_pacific: bool):
            
            visited = pacific if from_pacific else atlantic
            
            visited.add((row,col))

            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if (
                     0 <= nr < rows
                     and 0 <= nc < cols
                     and (nr, nc) not in visited
                     and heights[nr][nc] >= heights[row][col]
                ):
                    dfs(nr, nc, from_pacific)

            

        for row in range(rows):
            # check from pacific left
            dfs(row, 0, True)

            # check from atlantic right
            dfs(row, cols - 1, False)


        for col in range(cols):
            # check from pacific top
            dfs(0, col, True)

            # check from atlantic bottom
            dfs(rows - 1, col, False)

        return [[r,c] for r, c in (pacific & atlantic)]


        """
            heights = [
                [4,2,7,3,4],
                [7,4,6,4,7],
                [6,3,5,3,6]
            ]

            row 1
            

        """