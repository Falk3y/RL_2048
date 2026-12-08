from game2048.game import move ,MOVES ,legal_moves ,is_game_over, SIZE, get_highest_tile, print_board
from game2048.board import new_board, spawn_tile

KEYS = {
    "w": "up",
    "s": "down",
    "a": "left",
    "d": "right",
}

def main():
    board = new_board(SIZE)
    spawn_tile(board)
    spawn_tile(board)
    score = 0
    
    while True:

        highest_tile = get_highest_tile(board)
        print_board(board)
        print("Your score: ", score)
        print(f"Highest tile is: {highest_tile}")
        key = input("Choose your move [w/s/a/d] or exit [q]: ")

        if key == "q":
            return
        print()
        if key not in KEYS:
            print("Wrong move, try again.")
            continue

        direction = KEYS[key]
        if direction not in legal_moves(board):
            print("This move do not change anything")
            continue
        
        new, new_score = move(board, direction)

        if new == board:
            print("Wrong move, you can't do that")
            print()
            continue

        board = new
        spawn_tile(board)
        score += new_score

        if is_game_over(board):
            print_board(board)
            print("The game is over, your score is: ", score)
            return


if __name__ == "__main__":
    main()