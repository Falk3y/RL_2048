def new_board(size = 4):
    return [[0] * size for i in range(size)]

def print_board(board):
    for row in board:
        print(row)

board = new_board()
board[2][2] = 2
print_board(board)