import time
from collections import Counter

from game2048.game import move ,legal_moves ,is_game_over, SIZE, get_highest_tile
from game2048.board import new_board, spawn_tile
from game2048.env import Game2048Env, ACTIONS

def play_game(agent, size=SIZE):
    env = Game2048Env(size = size)
    state = env.reset()
    done = False
    moves = 0
    while not done:
        direction = agent(state)
        action = ACTIONS.index(direction)
        state, reward, done = env.step(action)
        moves += 1

    return env.score, get_highest_tile(state), moves
'''
    board = new_board(SIZE)
    spawn_tile(board)
    spawn_tile(board)
    score = 0
    moves = 0

    while True:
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
'''

def calculate_mean(values):
    sum = 0
    for i in range(len(values)):
        sum += values[i]
    mean = sum / len(values)
    return mean

def get_max(values):
    max = values[0]
    for i in values:
        if i > max:
            max = i
    return max


def evaluate(agent, iterations):
    scores = []
    highest_tiles = []
    moves = []

    start = time.perf_counter()

    for i in range(iterations):
        score, highest_tile, move = play_game(agent)
        scores.append(score)
        highest_tiles.append(highest_tile)
        moves.append(move)
    elapsed = time.perf_counter() - start

    return {
        "games": iterations,
        "avg_score": calculate_mean(scores),
        "max_score": get_max(scores),
        "avg_moves": calculate_mean(moves),
        "time": elapsed,
        "time_per_game": elapsed / iterations,
        "max_tile": get_max(highest_tiles),
    }


def print_report(name, stats):
    
    print(f"{name} stats")
    print("Iterations: ",stats["games"])
    print("Avg score: ", stats["avg_score"])
    print("Max score: ", stats["max_score"])
    print("Avg moves: ", stats["avg_moves"])
    print("Max tile: ", stats["max_tile"])
    print(f"Evaluation time: {stats["time"]:.2f} s, which gives {stats["time_per_game"] * 1000:.2f} ms per game.")

'''
if __name__ == "__main__":
    stats = evaluate(random_agent, 1000)
    print_report("Random agent", stats)

    stats = evaluate(greedy_agent, 1000)
    print_report("Greedy agent", stats)

    stats = evaluate(priority_agent, 1000)
    print_report("Priority agent", stats)
'''