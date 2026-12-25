class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check the row
        for row in range(9):
            seen = set()
            for i in range(9):
                if board[row][i] == ".": continue
                if board[row][i] in seen: return False
                seen.add(board[row][i])
        
        # check the column
        for col in range(9):
            seen = set()
            for j in range(9):
                if board[j][col] == ".": continue
                if board[j][col] in seen: return False
                seen.add(board[j][col])

        # check for a box
        def check_box(square: int) -> bool:
            seen = set()
            for i in range(3):
                for j in range(3):
                    row = (square // 3) * 3 + i
                    col = (square % 3) * 3 + j
                    if board[row][col] == ".": continue
                    if board[row][col] in seen: return False
                    seen.add(board[row][col])
            return True

        for square in range(9):
            if not check_box(square): return False
        
        return True
        