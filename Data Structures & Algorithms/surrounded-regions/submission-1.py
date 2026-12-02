from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return

        m = len(board)
        n = len(board[0])
        q = deque()


        for row in range(m):
            if board[row][0] == "O":
                board[row][0] = "#"
                q.append((row, 0))
            if board[row][n - 1] == "O":
                board[row][n - 1] = "#"
                q.append((row, n - 1))
                
        for col in range(n):
            if board[0][col] == "O":
                board[0][col] = "#"
                q.append((0, col))
            if board[m - 1][col] == "O":
                board[m - 1][col] = "#"
                q.append((m - 1, col))

        directions = [(-1,0), (1,0), (0,1), (0,-1)]

        while q:
            r,c = q .popleft()

            for dr,dc in directions:
                    nr , nc = r + dr, c + dc
                    if (0 <= nr < m and 0 <= nc < n and board[nr][nc] == "O"):
                        board[nr][nc] = "#"
                        q.append((nr,nc))

        for row in range(m):
            for col in range(n):
                if board[row][col] == "#":
                    board[row][col] = "O"
                elif board[row][col] == "O":
                    board[row][col] = "X"

        """
            traverse boundaries, if O mark as # and append to q

            run bfs on q, marking the attached O cells as #

            do a final pass through entire board, 

        """
