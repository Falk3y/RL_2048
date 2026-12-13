import random
import pickle
from pathlib import Path
from collections import defaultdict
from game2048.env import state_to_key #Game2048Env, ACTIONS


class QAgent:
    def __init__(self, learning_rate=0.1, discount_factor=0.95, exploration_rate=1.0):
        self.Q = defaultdict(float)
        self.learning_rate = learning_rate          # alpha
        self.discount_factor = discount_factor      # gamma
        self.exploration_rate = exploration_rate    # epsilon

    def get_q(self, state, action):
        return self.Q.get((state_to_key(state), action), 0.0)

    def best_action(self, state, legal_actions):
        best_actions = []
        best_q = -10
        for action in legal_actions:
            q = self.get_q(state, action)
            if q > best_q:
                best_q = q
                best_actions = [action]
            elif q == best_q:
                best_actions.append(action)
        return random.choice(best_actions)

    def best_value(self, state, legal_actions):
        if not legal_actions:
            return 0.0
        return max(self.get_q(state, action) for action in legal_actions)

    def update_q_value(self, state, action, reward, next_state, next_legal_actions, done):
        if not done:
            target = reward + self.discount_factor * self.best_value(next_state, next_legal_actions)
        else:
            target = reward

        current_q = self.get_q(state, action)
        new_q = current_q + self.learning_rate * (target - current_q)
        self.Q[(state_to_key(state), action)] = new_q

    def act(self, state, legal_actions):
        if random.random() < self.exploration_rate:
            return random.choice(legal_actions)
        return self.best_action(state, legal_actions)

    def decay_exploration(self, decay=0.99999, minimum=0.05):     # default decay = 0.999, minimum = 0.05
        self.exploration_rate = max(minimum, self.exploration_rate * decay)

    def save(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "Q": dict(self.Q),
            "learning_rate": self.learning_rate,
            "discount_factor": self.discount_factor,
            "exploration_rate": self.exploration_rate,
        }
        with open(path, "wb") as f:
            pickle.dump(data, f, protocol=pickle.HIGHEST_PROTOCOL)

    @classmethod
    def load(cls, path):
        with open(path, "rb") as f:
            data = pickle.load(f)
        agent = cls(
            learning_rate=data["learning_rate"],
            discount_factor=data["discount_factor"],
            exploration_rate=data["exploration_ratee"],
        )
        agent.Q.update(data["Q"])
        return agent

if __name__ == "__main__":
    agent = QAgent()
    board = [[2, 0], [0, 2]]
    key = state_to_key(board)

    print([agent.best_action(board, [0, 1, 2, 3]) for _ in range(10)])

    agent.Q[(key, 0)] = 5.0
    agent.Q[(key, 2)] = 1.0
    print(agent.best_action(board, [0, 1, 2, 3]))
    print(agent.best_action(board, [1, 2, 3]))      
