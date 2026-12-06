from game2048.moves import merge_row_left, merge_row_right, move_left, move_right, move_down, move_up
import random


def new_board(size):
    return [[0] * size for i in range(size)]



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
