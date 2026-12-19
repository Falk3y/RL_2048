import random
import pickle
from pathlib import Path
from collections import defaultdict
from game2048.env import Game2048Env, canonical_key
from game2048.game_logic import legal_moves, move

class AfterstatesAgent:
    def __init__(self, discount_factor=0.95, exploration_rate=1.0, min_learning_rate=0.01):
        self.V = defaultdict(float)
        self.N = defaultdict(int)
        self.discount_factor = discount_factor      # gamma
        self.exploration_rate = exploration_rate    # epsilon
        self.min_learning_rate = min_learning_rate


    def get_v(self, after):
        return self.V.get((canonical_key(after)), 0.0)


    def best_move(self, board, legal_actions):
        options = []
        for action in legal_actions:
            after, reward = move(board, action)
            score = reward + self.discount_factor * self.get_v(after)
            options.append((action, after, reward, score))

        best_score = max(option[3] for option in options)
        best = [option for option in options if option[3] == best_score]
        return random.choice(best)

    def act(self, board, legal_actions):
        if random.random() < self.exploration_rate:
            action = random.choice(legal_actions)
            after, _ = move(board, action)
            return action, after
        action, after, _, _ = self.best_move(board, legal_actions)
        return action, after

    def update(self, after, target):
        key = canonical_key(after)
        self.N[key] += 1
        alpha = max(1/self.N[key], self.min_learning_rate)
        current = self.V.get(key, 0.0)
        self.V[key] = current + alpha * (target - current)


    def play(self, board):
        action, _, _, _ = self.best_move(board, legal_moves(board))
        return action


    def decay_exploration(self, decay=0.99999, minimum=0.05):     # default decay = 0.999, minimum = 0.05
        self.exploration_rate = max(minimum, self.exploration_rate * decay)


    def save(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "V": dict(self.V),
            "N": dict(self.N),
            "discount_factor": self.discount_factor,
            "exploration_rate": self.exploration_rate,
            "min_learning_rate": self.min_learning_rate
        }
        with open(path, "wb") as f:
            pickle.dump(data, f, protocol=pickle.HIGHEST_PROTOCOL)


    @classmethod
    def load(cls, path):
        with open(path, "rb") as f:
            data = pickle.load(f)
        agent = cls(
            discount_factor=data["discount_factor"],
            exploration_rate=data["exploration_rate"],
            min_learning_rate=data["min_learning_rate"]
        )
        agent.V.update(data["V"])
        agent.N.update(data["N"])
        return agent


if __name__ == "__main__":
    agent = AfterstatesAgent(discount_factor=0.99, exploration_rate=0.3)
    agent.V[(canonical_key([[2, 0], [0, 2]]), 1)] = 3.5
    agent.V[(canonical_key([[4, 2], [0, 0]]), 3)] = -1.25

    agent.save("results/test_q.pkl")
    loaded = AfterstatesAgent.load("results/test_q.pkl")

    assert loaded.V == agent.V
    assert loaded.discount_factor == 0.99
    assert loaded.exploration_rate == 0.3
    assert loaded.get_v([[2, 0], [0, 2]], 1) == 3.5
    print("read/write OK") 
