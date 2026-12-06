def new_board(size):
    return [[0] * size for i in range(size)]

def print_board(board):
    for row in board:
        print(row)


def merge_row_left(row):
    tiles = [x for x in row if x != 0]

    merged = []
    i = 0
    while i < len(tiles):
        if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:
            merged.append(tiles[i] * 2)
            i += 2
        else:
            merged.append(tiles[i])
            i += 1
    merged += [0] * (len(row) - len(merged))
    return merged

def move_left(board):
    new_board = []
    new_row = []

    for row in board:
        new_row = merge_row_left(row)
        new_board.append(new_row)
    return new_board

board = new_board(4)
board[2][1] = 2
board[2][2] = 2
board[2][0] = 4
board[3][3] = 2
print_board(board)
print("---------------")
board = move_left(board)
print_board(board)
