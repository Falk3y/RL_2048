from game2048.agents.agents import random_agent, greedy_agent, priority_agent
from game2048.agents.q_learning import QAgent, make_greedy_policy
from game2048.evaluate import evaluate, print_report

SIZE = 3
N_GAMES = 10_000

if __name__ == "__main__":

    agent = QAgent.load("results/q_3x3.pkl")
    print("Loaded Q table, entries:", len(agent.Q))
    q_policy = make_greedy_policy(agent)

    agents = {
        "random": random_agent,
        "greedy": greedy_agent,
        "priority": priority_agent,
        "Q-agent": q_policy,
    }
    for name, a in agents.items():
        print_report(name, evaluate(a, N_GAMES))
        print()