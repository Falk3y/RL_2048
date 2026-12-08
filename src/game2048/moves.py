

def merge_row_left(row):
    tiles = [x for x in row if x != 0]

    merged = []
    score = 0
    i = 0
    while i < len(tiles):
        if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:
            merged.append(tiles[i] * 2)
            score += tiles[i] * 2
            i += 2
        else:
            merged.append(tiles[i])
            i += 1
    merged += [0] * (len(row) - len(merged))
    return merged, score


def move_left(board):
    new_board = []
    new_row = []
    total_score = 0
    for row in board:
        new_row, score = merge_row_left(row)
        new_board.append(new_row)
        total_score += score
    return new_board, total_score


def merge_row_right(row):
    tiles = [x for x in row if x != 0]

    merged = []
    score = 0
    i = len(tiles) - 1
    while i >= 0:
        if i - 1 >=0 and tiles[i] == tiles[i-1]:
            merged.append(tiles[i] * 2)
            score += tiles[i] * 2
            i -= 2
        else:
            merged.append(tiles[i])
            i -= 1

    merged.reverse()
    merged = [0] * (len(row) - len(merged)) + merged
    return merged, score


def move_right(board):
    new_board = []
    new_row = []
    total_score = 0
    for row in board:
        new_row, score = merge_row_right(row)
        new_board.append(new_row)
        total_score += score
    return new_board, total_score


def get_column(board, c):
    return [board[r][c] for r in range(len(board))]


def set_column(board, c, column):
    for r in range(len(board)):
        board[r][c] = column[r]


def move_up(board):
    new_board = [row[:] for row in board]
    total_score = 0
    for c in range(len(board)):
        column = get_column(board, c)
        merged, score = merge_row_left(column)
        set_column(new_board, c, merged)
        total_score += score
    return new_board, total_score


def move_down(board):
    new_board = [row[:] for row in board]
    total_score = 0
    for c in range(len(board)):
        column = get_column(board, c)
        merged, score = merge_row_right(column)
        set_column(new_board, c, merged)
        total_score += score
    return new_board, total_score