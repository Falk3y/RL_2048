## board.py 
import random
from game2048.moves import move_left, move_right, move_down, move_up

SIZE = 3

ACTIONS = [move_up, move_down, move_left, move_right]

UP, DOWN, LEFT, RIGHT = 0, 1, 2, 3

FLIP_MOVES = {
    UP: UP,
    DOWN: DOWN,
    LEFT: RIGHT,
    RIGHT: LEFT,
}

ROTATE_MOVES = {
    UP: RIGHT,
    DOWN: LEFT,
    LEFT: UP,
    RIGHT: DOWN,
}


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


def rotate_action(action):
    return ROTATE_MOVES[action]


def flip(board):
    return [row[::-1] for row in board]


def flip_action(action):
    return FLIP_MOVES[action]

"""
def all_versions(board):
    versions = []
    b = board
    for i in range(4):
        versions.append(b)
        versions.append(flip(b))
        b = rotate(b)
    return versions


def canonical_key(board):
    return min(state_to_key(b) for b in all_versions(board))
"""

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


if __name__ == "__main__":
    board = new_board(3)
    spawn_tile(board)
    spawn_tile(board)
    print_board(board)
    print("Rotated board:")
    board_r = rotate(board)
    print_board(board_r)
    print("Flipped board:")
    board_f = flip(board)
    print_board(board_f)
    print()

    action = LEFT
    print(action)
    print(rotate_action(action))
    print(flip_action(action))

    print_board(board)
    board = move(rotate(board), rotate_action(action))
    print_board(board)