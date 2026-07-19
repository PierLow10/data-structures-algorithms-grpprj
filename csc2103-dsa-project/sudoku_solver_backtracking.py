# sudoku_solver_backtracking.py
# IMPORT FORMATTERS HERE
from formatters import print_section_header, print_sudoku_grid

def isSafe(mat, row, col, num):
    for x in range(9):
        if mat[row][x] == num:
            return False
    for x in range(9):
        if mat[x][col] == num:
            return False
    startRow = row - (row % 3)
    startCol = col - (col % 3)
    for i in range(3):
        for j in range(3):
            if mat[i + startRow][j + startCol] == num:
                return False
    return True

def solveSudokuRec(mat, row, col):
    if row == 8 and col == 9:
        return True
    if col == 9:
        row += 1
        col = 0
    if mat[row][col] != 0:
        return solveSudokuRec(mat, row, col + 1)
    for num in range(1, 10):
        if isSafe(mat, row, col, num):
            mat[row][col] = num
            if solveSudokuRec(mat, row, col + 1):
                return True
            mat[row][col] = 0
    return False

def solveSudoku(mat):
    return solveSudokuRec(mat, 0, 0)

def run_sudoku_solver():
    mat = [
        [3, 0, 6, 5, 0, 8, 4, 0, 0],
        [5, 2, 0, 0, 0, 0, 0, 0, 0],
        [0, 8, 7, 0, 0, 0, 0, 3, 1],
        [0, 0, 3, 0, 1, 0, 0, 8, 0],
        [9, 0, 0, 8, 6, 3, 0, 0, 5],
        [0, 5, 0, 0, 9, 0, 6, 0, 0],
        [1, 3, 0, 0, 0, 0, 2, 5, 0],
        [0, 0, 0, 0, 0, 0, 0, 7, 4],
        [0, 0, 5, 2, 0, 6, 3, 0, 0]
    ]
    
    # USE FORMATTERS HERE
    print_section_header("Problem 2: Sudoku Solver (Backtracking)")
    print_sudoku_grid(mat, title="Initial Unsolved Grid Layout")
    
    print("\n[Processing via Manual Backtracking Search...]")
    if solveSudoku(mat):
        print_sudoku_grid(mat, title="Successfully Solved Board Grid")
    else:
        print("\n[ERROR] No valid configuration layout exists for this puzzle.")

if __name__ == "__main__":
    run_sudoku_solver()