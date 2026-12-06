from game2048.moves import merge_row_left, merge_row_right, move_left, move_right, move_down, move_up
import random


def new_board(size):
    return [[0] * size for i in range(size)]

def print_board(board):
    for row in board:
        print(row)


def player_move():
    allowed = {"w", "s", "a", "d"}
    while True:
        move = input("Choose your move [w/s/a/d]: ")
        if move in allowed:
            return move
        print("Wrong move.")

def spawn_tile(board):
    empty = []
    for r in range(len(board)):
        for c in range(len(board[r])):
            if board[r][c] == 0:
                empty.append((r, c))

    if not empty:
        return

    r, c = random.choice(empty)
    board[r][c] = 4 if random.random() < 0.1 else 2

board = new_board(4)
board[2][1] = 2
board[2][2] = 2
board[2][0] = 4
board[3][3] = 2
print_board(board)
board = move_right(board)
print_board(board)
