from game2048.board import new_board, spawn_tile
from game2048.moves import move_left, move_right, move_down, move_up

size = 4


def print_board(board):
    for row in board:
        print(row)


def player_move(board, key):
    allowed = {"w", "s", "a", "d"}

    #move = input("Choose your move [w/s/a/d]: ")
    if key not in allowed:
        exit

    if key == "w":
       board = move_up(board)
    elif key == "s":
        board = move_down(board)
    elif key == "a":
        board = move_left(board)
    elif key == "d":
        board = move_right(board)

    return board

def main():

    board = new_board(size)
    spawn_tile(board)
    spawn_tile(board)

    while True:
        print_board(board)
        key = input("Choose your move [w/s/a/d]: ")
        new = player_move(board, key)
        #print(new)

        if new == board:
            print("Wrong move, you can't do that")
            continue

        board = new
        spawn_tile(board)
        print("------------")





if __name__ == "__main__":
    main()