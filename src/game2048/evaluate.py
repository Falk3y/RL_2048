import time
from collections import Counter

from game2048.game import move ,legal_moves ,is_game_over, SIZE, get_highest_tile
from game2048.board import new_board, spawn_tile
from game2048.agents import random_agent, play_game

def calculate_mean(values):
    sum = 0
    for i in range(len(values)):
        sum += values[i]
        print(sum)
    mean = sum / len(values)
    return mean

def get_max(values):
    max = values[0]
    for i in range(len(values) - 1):
        if values[i+1] > values[i]:
            max = values[i+1]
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
        "avg_moves": calculate_mean(move),
        "time": elapsed,
    }


def print_report(name, stats):
    ...