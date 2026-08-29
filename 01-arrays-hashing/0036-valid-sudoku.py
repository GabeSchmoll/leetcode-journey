"""
<LC #36>. <Valid Sudoku> — <Medium>
https://leetcode.com/problems/valid-sudoku/description/

Given an uncompleted 9 x 9 Sudoku board, return true if it is valid 
according to Sudoku rules, otherwise return false. 

---

Determine if a 9 x 9 Sudoku board is valid. Only the filled 
cells need to be validated according to the following rules:

1. Each row must contain the digits 1-9 without repetition.
2. Each column must contain the digits 1-9 without repetition.
3. Each of the nine 3 x 3 sub-boxes of the grid must contain the
digits 1-9 without repetition.

Note:
    A Sudoku board (partially filled) could be valid but is not 
    necessarily solvable.
    Only the filled cells need to be validated according to the 
    mentioned rules.

Example 1:
    Input: board = 
    [["5","3",".",".","7",".",".",".","."]
    ,["6",".",".","1","9","5",".",".","."]
    ,[".","9","8",".",".",".",".","6","."]
    ,["8",".",".",".","6",".",".",".","3"]
    ,["4",".",".","8",".","3",".",".","1"]
    ,["7",".",".",".","2",".",".",".","6"]
    ,[".","6",".",".",".",".","2","8","."]
    ,[".",".",".","4","1","9",".",".","5"]
    ,[".",".",".",".","8",".",".","7","9"]]
    Output: true

Example 2:
    Input: board = 
    [["8","3",".",".","7",".",".",".","."]
    ,["6",".",".","1","9","5",".",".","."]
    ,[".","9","8",".",".",".",".","6","."]
    ,["8",".",".",".","6",".",".",".","3"]
    ,["4",".",".","8",".","3",".",".","1"]
    ,["7",".",".",".","2",".",".",".","6"]
    ,[".","6",".",".",".",".","2","8","."]
    ,[".",".",".","4","1","9",".",".","5"]
    ,[".",".",".",".","8",".",".","7","9"]]
    Output: false
    Explanation: Same as Example 1, except with the 5 in the 
    top left corner being modified to 8. Since there are two 
    8's in the top left 3x3 sub-box, it is invalid.

Constraints:
    board.length == 9
    board[i].length == 9
    board[i][j] is a digit 1-9 or '.'.

Time: O(1)   Space: O(1)
"""


class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """

        rowValues = {}
        colValues = {}
        boxValues = {}

        # loop through rows 
        for r in range(9):
            # loop through colunms 
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                # check for duplicates in current row
                if (val in rowValues.setdefault(r, set())):
                    return False
                rowValues[r].add(val)
                # check for duplicates in current column
                if val in colValues.setdefault(c, set()): 
                    return False 
                colValues[c].add(val)
                # check for duplicates in current box 
                box = (r // 3, c // 3)
                if val in boxValues.setdefault(box, set()): 
                    return False
                boxValues[box].add(val)

        return True

    