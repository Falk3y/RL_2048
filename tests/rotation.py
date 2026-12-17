import random
from game2048.game_logic import new_board, spawn_tile, move, rotate_action, rotate, flip_action, flip, UP, DOWN, LEFT, RIGHT

for _ in range(1000):
    board = new_board(3)
    for _ in range(random.randint(2, 7)):
        spawn_tile(board)

    for action in [UP, DOWN, LEFT, RIGHT]:
        after, score = move(board, action)

        rot_after, rot_score = move(rotate(board), rotate_action(action))
        assert rot_after == rotate(after), f"rotate: wrong action for {action}"
        assert rot_score == score

        flip_after, flip_score = move(flip(board), flip_action(action))
        assert flip_after == flip(after), f"flip: wrong action for {action}"
        assert flip_score == score

print("symetries OK")