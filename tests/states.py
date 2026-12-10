import random
from game2048.env import Game2048Env, state_to_key



def count_states(size, n_games):
    env = Game2048Env(size = size)
    seen = set()

    for game in range(1, n_games + 1):
        state = env.reset()
        state = state_to_key(state)
        seen.add(state)
        done = False
        while not done:
            direction = random.choice(env.legal_actions())






seen = set()
env = Game2048Env(size = 2)
state = env.reset()
state = state_to_key(state)
seen.add(state)
env = Game2048Env(size = 4)
state = env.reset()
print(random.choice(env.legal_actions()))


