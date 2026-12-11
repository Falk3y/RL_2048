import random
from collections import defaultdict
from game2048.env import state_to_key #Game2048Env, ACTIONS


class QAgent:
    def __init__(self, learning_rate=0.1, discount_factor=0.95, exploration_rate=0.1):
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


if __name__ == "__main__":
    agent = QAgent()
    board = [[2, 0], [0, 2]]
    key = state_to_key(board)

    print([agent.best_action(board, [0, 1, 2, 3]) for _ in range(10)])

    agent.Q[(key, 0)] = 5.0
    agent.Q[(key, 2)] = 1.0
    print(agent.best_action(board, [0, 1, 2, 3]))
    print(agent.best_action(board, [1, 2, 3]))      
