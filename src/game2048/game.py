from game2048.board import new_board, spawn_tile
from game2048.moves import move_left, move_right, move_down, move_up

SIZE = 4

MOVES = {
    "up": move_up,
    "down": move_down,
    "left": move_left,
    "right": move_right,
}


def move(board, direction):
    return MOVES[direction](board)


def legal_moves(board):
    legal = []
    for direction in MOVES:
        #new_board = move(board, direction)
        new_board, _ = move(board, direction)   # tuple unpacking !!!
        if new_board != board:
            legal.append(direction)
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