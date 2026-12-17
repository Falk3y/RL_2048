
from game2048.game_logic import move, legal_moves, new_board, spawn_tile, flip, rotate


class Game2048Env:
    def __init__(self, size=4):
        self.size = size
        self.board = None
        self.score = 0
        self.done = True

    def reset(self):
        self.board = new_board(self.size)
        spawn_tile(self.board)
        spawn_tile(self.board)
        self.score = 0
        self.done = False
        return self._get_state()

    def _get_state(self):
        return [row[:] for row in self.board]


    def legal_actions(self):
        return legal_moves(self.board)


    def step(self, action):
        if self.done:
            raise RuntimeError("Game over. Run reset().")

        if action not in self.legal_actions():
            raise ValueError(f"Illegal move: {action}")

        self.board, reward = move(self.board, action)
        spawn_tile(self.board)
        self.score += reward
        self.done = len(self.legal_actions()) == 0

        return self._get_state(), reward, self.done


def state_to_key(board):
    return tuple(tuple(row) for row in board)

def all_versions(board):
    versions = []
    b = board
    for i in range(4):
        versions.append(b)
        versions.append(flip(b))
        b = rotate(b)
    return versions


def canonical_key(board):
    return min(state_to_key(b) for b in all_versions(board))


if __name__ == "__main__":
    import random

    env = Game2048Env(size=3)
    state = env.reset()
    done = False
    while not done:
        action = random.choice(env.legal_actions())
        state, reward, done = env.step(action)

    print("score:", env.score)
    print("Final board:", state)

        


