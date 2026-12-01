class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        result = True
        rows = {}
        cols = {}
        boxes = {}

        for row, rowList in enumerate(board):
            for col, cell in enumerate(board[row]):
                if cell != ".":

                    if row not in rows:
                        rows[row] = set()
                    if col not in cols:
                        cols[col] = set()
                    if cell in rows[row] or cell in cols[col]:
                        return False
                    rows[row].add(cell)
                    cols[col].add(cell)

                    #set up box num

                    box = (row // 3, col // 3)

                    if box not in boxes:
                        boxes[box] = set()
                    if cell in boxes[box]:
                        return False
                    boxes[box].add(cell)
        return True




