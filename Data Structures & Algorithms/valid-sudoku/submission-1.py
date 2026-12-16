class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = []
        cols = []
        squares = []
        for i in range(9):
            rows.append(set())
            cols.append(set())
            squares.append(set())

        for r in range(len(board)):
            for c in range(len(board[0])):
                if r <= 2 and c <= 2:
                    s = 0
                elif r <= 2 and c <= 5:
                    s = 1
                elif r <= 2 and c <= 8:
                    s = 2
                elif r <= 5 and c <= 2:
                    s = 3
                elif r <= 5 and c <= 5:
                    s = 4
                elif r <= 5 and c <= 8:
                    s = 5
                elif r <= 8 and c <= 2:
                    s = 6
                elif r <= 8 and c <= 5:
                    s = 7
                elif r <= 8 and c <= 8:
                    s = 8

                if board[r][c] in rows[r] or \
                    board[r][c] in cols[c] or \
                    board[r][c] in squares[s]:
                    return False
                elif "1" <= board[r][c] and board[r][c] <= "9":
                    rows[r].add(board[r][c])
                    cols[c].add(board[r][c])
                    squares[s].add(board[r][c])

        return True
                