## board.py 
import random
from game2048.moves import move_left, move_right, move_down, move_up

SIZE = 3

ACTIONS = [move_up, move_down, move_left, move_right]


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


def rotate(board):
    return [list(row) for row in zip(*board[::-1])]


def flip(board):
    return [row[::-1] for row in board]


def move(board, action):
    return ACTIONS[action](board)


def legal_moves(board):
    legal = []
    for action in range(len(ACTIONS)):
        new_board, _ = move(board, action)
        if new_board != board:
            legal.append(action)
    return legal


def is_game_over(board):
    return not legal_moves(board)


def print_board(board):
    for row in board:
        print(" ".join(f"{x:>5}" if x != 0 else f"{'.':>5}" for x in row))
    print()


def get_highest_tile(board):
    tiles = []
    for row in board:
        for tile in row:
            tiles.append(tile)
            
    highest_tile = tiles[0]
    for tile in tiles[1:]:
        if tile > highest_tile:
            highest_tile = tile

    return highest_tile