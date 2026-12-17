from game2048.env import Game2048Env, canonical_key
from game2048.agents.afterstates import AfterstatesAgent
import matplotlib.pyplot as plt
import time

def train(agent, env , n_episodes, log_every = 1000):
    scores = []

    episodes = []
    v_entries = []
    avgscores = []
    
    for episode in range(1, n_episodes + 1):
        state = env.reset()
        legal = env.legal_actions()
        done = False

        while not done:
            action, after = agent.act(state, legal)
            next_state, reward, done = env.step(action)
            next_legal_actions = env.legal_actions()
            if done:
                target = 0
            else:
                _, _, _, target = agent.best_move(next_state, next_legal_actions)
            
            agent.update(after, target)
            state = next_state
            legal = next_legal_actions

        agent.decay_exploration()
        scores.append(env.score)

        if episode % log_every == 0:
            recent = scores[-log_every:]
            avg = sum(recent) / len(recent)
            avgscores.append(avg)
            episodes.append(episode)
            v_entries.append(len(agent.V))
            
            print(
                f"episode {episode:>6} | Average score (last {log_every}): {avg:8.1f} "
                f"| epsilon: {agent.exploration_rate:.3f} | V Entries: {len(agent.V)}"
            )

    plt.xlabel("Episodes")
    plt.ylabel("V entries")
    plt.subplot(2, 1, 1)
    plt.plot(episodes, v_entries)

    plt.xlabel("Episodes")
    plt.ylabel("Avg scores")
    plt.subplot(2, 1, 2)
    plt.plot(episodes, avgscores)
    plt.show()

    return scores

"""
if __name__ == "__main__":
    env = Game2048Env(size=3)
    agent = QAgent(learning_rate=0.1, discount_factor=0.95, exploration_rate=1.0,
                   visit_based_lr=True, min_learning_rate=0.01)
    train(agent, env, n_episodes=1_000_000)
    agent.save("results/q_3x3_g095_visits.pkl")
"""
if __name__ == "__main__":
    start = time.perf_counter()
    #agent = AfterstatesAgent.load("results/3x3_afterstates/AS_3M_g099.pkl")
    agent = AfterstatesAgent(discount_factor=0.99)
    env = Game2048Env(size=3)
    train(agent, env, n_episodes=1_000_000)
    agent.save("results/3x3_afterstates/AS_1M_g099_canon.pkl")
    elapsed = time.perf_counter() - start
    print(f"Training time {elapsed/3600:.2f} h")
