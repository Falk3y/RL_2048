import random
import pickle
from pathlib import Path
from collections import defaultdict
from game2048.env import state_to_key, Game2048Env, ACTIONS
from game2048.game import legal_moves

class QAgent:
    def __init__(self, learning_rate=0.1, discount_factor=0.95, exploration_rate=1.0,
                 visit_based_lr=False, min_learning_rate=0.01):
        self.Q = defaultdict(float)
        self.N = defaultdict(int)
        self.learning_rate = learning_rate          # alpha
        self.discount_factor = discount_factor      # gamma
        self.exploration_rate = exploration_rate    # epsilon
        self.visit_based_lr = visit_based_lr        # True: alpha = max(1/N, min)
        self.min_learning_rate = min_learning_rate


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
        if  done:
            target = reward
        else:
            target = reward + self.discount_factor * self.best_value(next_state, next_legal_actions)

        key = (state_to_key(state), action)
        self.N[key] += 1

        if self.visit_based_lr:
            alpha = max(1/self.N[key], self.min_learning_rate)
        else:
            alpha = self.learning_rate

        current_q = self.get_q(state, action)
        new_q = current_q + alpha * (target - current_q)
        self.Q[key] = new_q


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
            "N": dict(self.N),
            "learning_rate": self.learning_rate,
            "discount_factor": self.discount_factor,
            "exploration_rate": self.exploration_rate,
            "visit_based_lr": self.visit_based_lr,
            "min_learning_rate": self.min_learning_rate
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
            exploration_rate=data["exploration_rate"],
            visit_based_lr=data["visit_based_lr"],
            min_learning_rate=data["min_learning_rate"]
        )
        agent.Q.update(data["Q"])
        agent.N.update(data.get("N", {}))
        return agent


def make_greedy_policy(q_agent):
    def policy(board):
        legal = [i for i, d in enumerate(ACTIONS) if d in legal_moves(board)]
        return ACTIONS[q_agent.best_action(board, legal)]
    return policy


if __name__ == "__main__":
    agent = QAgent(discount_factor=0.99, exploration_rate=0.3)
    agent.Q[(state_to_key([[2, 0], [0, 2]]), 1)] = 3.5
    agent.Q[(state_to_key([[4, 2], [0, 0]]), 3)] = -1.25

    agent.save("results/test_q.pkl")
    loaded = QAgent.load("results/test_q.pkl")

    assert loaded.Q == agent.Q
    assert loaded.discount_factor == 0.99
    assert loaded.exploration_rate == 0.3
    assert loaded.get_q([[2, 0], [0, 2]], 1) == 3.5
    print("read/write OK") 
