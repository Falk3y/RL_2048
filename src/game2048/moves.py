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

def merge_row_right(row):
    tiles = [x for x in row if x != 0]

    merged = []
    i = len(tiles) - 1
    while i >= 0:
        if i - 1 >=0 and tiles[i] == tiles[i-1]:
            merged.append(tiles[i] * 2)
            i -= 2
        else:
            merged.append(tiles[i])
            i -= 1

    merged.reverse()
    merged = [0] * (len(row) - len(merged)) + merged
    return merged

def move_right(board):
    new_board = []
    new_row = []

    for row in board:
        new_row = merge_row_right(row)
        new_board.append(new_row)
    return new_board

def get_column(board, c):
    return [board[r][c] for r in range(len(board))]

def set_column(board, c, column):
    for r in range(len(board)):
        board[r][c] = column[r]

def move_up(board):
    new_board = [row[:] for row in board]
    for c in range(len(board)):
        column = get_column(board, c)
        merged = merge_row_left(column)
        set_column(new_board, c, merged)
    return new_board

def move_down(board):
    new_board = [row[:] for row in board]
    for c in range(len(board)):
        column = get_column(board, c)
        merged = merge_row_right(column)
        set_column(new_board, c, merged)
    return new_board