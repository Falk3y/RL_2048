import random
from game2048.game import move ,legal_moves ,is_game_over, SIZE, get_highest_tile
from game2048.board import new_board, spawn_tile


def random_agent(board):
    legal_moves_list = legal_moves(board)
    direction = random.choice(legal_moves_list)
    return direction


def play_game(agent):

    board = new_board(SIZE)
    spawn_tile(board)
    spawn_tile(board)
    score = 0
    moves = 0

    while True:
    #while not is_game_over(board):
        legal = legal_moves(board)
        if not legal:
             break
        
        direction = agent(board)
        assert direction in legal, f"Agent returned illegal move: {direction}"
        
        new, gained = move(board, direction)

        board = new
        spawn_tile(board)
        score += gained
        moves += 1
        if is_game_over(board):
            break
    
    return score, get_highest_tile(board), moves


if __name__ == "__main__":
    score, highest_tile, moves = play_game(random_agent)
    print("Score: ", score)
    print("Highest tile: ", highest_tile)
    print("Moves: ", moves)
