from game2048.board import new_board, spawn_tile
from game2048.moves import move_left, move_right, move_down, move_up

size = 4


def print_board(board):
    for row in board:
        print(" ".join(f"{x:>5}" if x != 0 else f"{'.':>5}" for x in row))
    print()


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

def get_score(board):
    score = 0
    for row in board:
        for i in row:
            score += i
    return score

def main():

    board = new_board(size)
    spawn_tile(board)
    spawn_tile(board)
    score = get_score(board)
    while True:
        print_board(board)
        print("Your score: ", score)
        key = input("Choose your move [w/s/a/d]: ")
        new = player_move(board, key)

        if new == board:
            print("Wrong move, you can't do that")
            continue

        board = new
        spawn_tile(board)
        score = get_score(board)
        #print("------------")


if __name__ == "__main__":
    main()