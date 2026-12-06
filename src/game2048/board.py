from game2048.moves import merge_row_left, merge_row_right, move_left, move_right



def new_board(size):
    return [[0] * size for i in range(size)]

def print_board(board):
    for row in board:
        print(row)
    print("------------")

board = new_board(4)
board[2][1] = 2
board[2][2] = 2
board[2][0] = 4
board[3][3] = 2
print_board(board)
board = move_right(board)
print_board(board)
