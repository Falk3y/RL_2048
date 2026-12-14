from game2048.agents.agents import random_agent, greedy_agent, priority_agent
from game2048.agents.q_learning import QAgent, make_greedy_policy
from game2048.evaluate import evaluate, print_report
from game2048.env import Game2048Env, state_to_key

SIZE = 3
N_GAMES = 10_000

def measure_coverage(agent, size, n_games=1000):
    known_states = {state_key for state_key, _ in agent.Q}
    env = Game2048Env(size=size)
    total = 0
    known = 0

    for _ in range(n_games):
        state = env.reset()
        done = False
        while not done:
            total += 1
            if state_to_key(state) in known_states:
                known += 1
            action = agent.best_action(state, env.legal_actions())
            state, _, done = env.step(action)

    return known / total


if __name__ == "__main__":

    agent = QAgent.load("results/q_3x3_g095_visits_5M.pkl")
    print("Loaded Q table, entries:", len(agent.Q))
    q_policy_5M = make_greedy_policy(agent)

    q_policy_3M = make_greedy_policy(QAgent.load("results/q_3x3_g095_visits_3M.pkl"))

    q_policy_1M = make_greedy_policy(QAgent.load("results/q_3x3_g095_visits.pkl"))
    q_policy_7M = make_greedy_policy(QAgent.load("results/q_3x3_g095_visits_7M.pkl"))
    q_policy_10M = make_greedy_policy(QAgent.load("results/q_3x3_g095_visits_10M.pkl"))
    q_policy_15M = make_greedy_policy(QAgent.load("results/q_3x3_g095_visits_15M.pkl"))

    agents = {
#        "Random": random_agent,
#        "Greedy": greedy_agent,
        "Priority": priority_agent,
        "Q-agent-1M": q_policy_1M,
        "Q-agent-3M": q_policy_3M,
        "Q-agent-5M": q_policy_5M,
        "Q-agent-7M": q_policy_7M,
        "Q-agent-10M": q_policy_10M,
        "Q-agent-15M": q_policy_15M,
    }
    for name, a in agents.items():
        print_report(name, evaluate(a, N_GAMES))
        print()

    print(f"Coverage: {measure_coverage(agent, SIZE):.1%}")