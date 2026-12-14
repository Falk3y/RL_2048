import random
from game2048.game_logic import move, legal_moves
from game2048.evaluate import play_game

UP, DOWN, LEFT, RIGHT = 0, 1, 2, 3

def random_agent(board):
    legal_moves_list = legal_moves(board)
    return random.choice(legal_moves_list)


def greedy_agent(board):
    best_moves = []
    best_score = -1
    for direction in legal_moves(board):
        _, gained = move(board, direction)
        if gained > best_score:
            best_score = gained
            best_moves = [direction]
        elif gained == best_score:
            best_moves.append(direction)
    return random.choice(best_moves)


def priority_agent(board):
    priority_list = [DOWN, LEFT, RIGHT, UP]
    legal = legal_moves(board)
    for direction in priority_list:
        if direction in legal:
            return direction





if __name__ == "__main__":
    print("Random agent game:")
    score, highest_tile, moves = play_game(random_agent)
    print("Score: ", score)
    print("Highest tile: ", highest_tile)
    print("Moves: ", moves)

    print("Greedy agent game:")
    score, highest_tile, moves = play_game(greedy_agent)
    print("Score: ", score)
    print("Highest tile: ", highest_tile)
    print("Moves: ", moves)

    print("Priority agent game:")
    score, highest_tile, moves = play_game(priority_agent)
    print("Score: ", score)
    print("Highest tile: ", highest_tile)
    print("Moves: ", moves)