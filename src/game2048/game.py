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

def is_game_over(board):
    
    board_up = move_up(board)
    board_down = move_down(board)
    board_left = move_left(board)
    board_right = move_right(board)

    if board_up == board_down == board_left == board_right:
        game_over = 1
        return game_over


def main():

    board = new_board(size)
    spawn_tile(board)
    spawn_tile(board)
    score = get_score(board)

    while True:
        print_board(board)
        print("Your score: ", score)
        key = input("Choose your move [w/s/a/d]: ")
        print("")
        new = player_move(board, key)

        if new == board:
            print("Wrong move, you can't do that")
            continue

        board = new
        spawn_tile(board)
        score = get_score(board)

        game_over = is_game_over(board)
        if game_over == 1:
            print_board(board)
            print("The game is over, your score is: ", score)
            return


if __name__ == "__main__":
    main()