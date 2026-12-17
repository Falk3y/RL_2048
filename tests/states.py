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
            action = random.choice(env.legal_actions())
            state, _, done = env.step(action)
            state = state_to_key(state)
            seen.add(state)

        if game in (10, 100, 1_000, 10_000, 100_000):
            print(f"{size}x{size} | after {game:>6} games: {len(seen):>9} different states")




if __name__ == "__main__":
    for size in ( 3, 4):
        count_states(size, 1_000_000)
        print()


