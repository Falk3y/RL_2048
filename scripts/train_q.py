from game2048.env import Game2048Env
from game2048.agents.q_learning import QAgent


def train(agent, env , n_episodes, log_every = 1000):
    scores = []
    
    for episode in range(1, n_episodes + 1):
        state = env.reset()
        legal = env.legal_actions()
        done = False

        while not done:
            action = agent.act(state, legal)
            next_state, reward, done = env.step(action)
            next_legal_actions = env.legal_actions()
            agent.update_q_value(state, action, reward, next_state, next_legal_actions, done)
            state = next_state
            legal = next_legal_actions

        agent.decay_exploration()
        scores.append(env.score)

        if episode % log_every == 0:
            recent = scores[-log_every:]
            avg = sum(recent) / len(recent)
            print(
                f"episode {episode:>6} | Average score (last {log_every}): {avg:8.1f} "
                f"| epsilon: {agent.exploration_rate:.3f} | Q Entries: {len(agent.Q)}"
            )

    return scores


if __name__ == "__main__":
    env = Game2048Env(size=2)
    agent = QAgent()
    train(agent, env, n_episodes=20_000)
