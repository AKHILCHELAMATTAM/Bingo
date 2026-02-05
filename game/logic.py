import random

SIZE = 5

def generate_board():
    numbers = list(range(1, 26))
    random.shuffle(numbers)
    board = [numbers[i*SIZE:(i+1)*SIZE] for i in range(SIZE)]
    return board

def mark_number(board, number):
    for i in range(SIZE):
        for j in range(SIZE):
            if board[i][j] == number:
                board[i][j] = 0
    return board

def count_completed_lines(board):
    lines = 0

    # Rows
    for row in board:
        if all(cell == 0 for cell in row):
            lines += 1

    # Columns
    for col in range(SIZE):
        if all(board[row][col] == 0 for row in range(SIZE)):
            lines += 1

    # Diagonals
    if all(board[i][i] == 0 for i in range(SIZE)):
        lines += 1

    if all(board[i][SIZE - i - 1] == 0 for i in range(SIZE)):
        lines += 1

    return lines

def bingo_letters(lines):
    return "BINGO"[:lines]
