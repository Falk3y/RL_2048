import time, csv, os
from datetime import datetime
from pathlib import Path
from collections import Counter
from game2048.env import Game2048Env

from game2048.game_logic import move, legal_moves, new_board, spawn_tile, flip, rotate, SIZE, get_highest_tile

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RESULTS_CSV = PROJECT_ROOT / "results" / "results.csv"

RESULT_FIELDS = ["date", "model", "board", "games",
                 "avg_score", "avg_moves", "max_tile", "pct_128"]

def play_game(agent, size=SIZE):
    env = Game2048Env(size = size)
    state = env.reset()
    done = False
    moves = 0
    while not done:
        action = agent(state)
        state, reward, done = env.step(action)
        moves += 1

    return env.score, get_highest_tile(state), moves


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

def log_result(model, size, stats, path=RESULTS_CSV):
    row = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "model": model,
        "board": f"{size}x{size}",
        "games": stats["games"],
        "avg_score": round(stats["avg_score"], 1),
        "avg_moves": round(stats["avg_moves"], 1),
        "max_tile": stats["max_tile"],
        "pct_128": round(stats["Percent of 128"], 4),
#        "time_per_game": round(stats["time_per_game"], 1),
    }

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    new_file = not path.exists()

    with open(path, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=RESULT_FIELDS)
        if new_file:
            writer.writeheader()
        writer.writerow(row)

def evaluate(agent, iterations):
    scores = []
    highest_tiles = []
    moves = []
    number_of_128 = 0
    number_of_256 = 0
    start = time.perf_counter()

    for i in range(iterations):
        score, highest_tile, move = play_game(agent)
        scores.append(score)
        highest_tiles.append(highest_tile)
        if highest_tile == 128:
            number_of_128 += 1
        elif highest_tile == 256:
            number_of_256 += 1
        moves.append(move)
    elapsed = time.perf_counter() - start

    return {
        "games": iterations,
        "avg_score": calculate_mean(scores),
        "max_score": get_max(scores),
        "avg_moves": calculate_mean(moves),
        "time": elapsed,
        "time_per_game": elapsed / iterations,
        "time_per_move": elapsed / sum(moves),
        "max_tile": get_max(highest_tiles),
        "Percent of 128": number_of_128 / iterations * 100,
        "Percent of 256": number_of_256 / iterations * 100,
    }


def print_report(name, stats):
    
    print(f"{name} stats on {SIZE}x{SIZE} board:")
    print("Iterations: ",stats["games"])
    print("Avg score: ", stats["avg_score"])
    print("Max score: ", stats["max_score"])
    print("Avg moves: ", stats["avg_moves"])
    print(f"Time per move: {(stats["time_per_move"] * 100_000):2f} us")
    print(f"Max tile: ", stats["max_tile"])
    print(f"Percentage of 128: {stats["Percent of 128"]:.2f}%"), 
    print(f"Percentage of 256: {stats["Percent of 256"]:.2f}%"),
    print(f"Evaluation time: {stats["time"]:.2f} s")




'''
if __name__ == "__main__":
    stats = evaluate(random_agent, 1000)
    print_report("Random agent", stats)

    stats = evaluate(greedy_agent, 1000)
    print_report("Greedy agent", stats)

    stats = evaluate(priority_agent, 1000)
    print_report("Priority agent", stats)
'''