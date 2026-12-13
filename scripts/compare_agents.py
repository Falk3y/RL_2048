from game2048.evaluate import evaluate, print_report
from game2048.agents.agents import random_agent, greedy_agent, priority_agent
from game2048.agents.q_learning import QAgent, make_greedy_policy
from game2048.game import SIZE



if __name__ == "__main__":
    stats = evaluate(random_agent, 10000)
    print_report(f"Random agent {SIZE}x{SIZE}", stats)

    stats = evaluate(greedy_agent, 10000)
    print_report(f"Greedy agent {SIZE}x{SIZE}", stats)

    stats = evaluate(priority_agent, 10000)
    print_report(f"Priority agent {SIZE}x{SIZE}", stats)

    agent = QAgent.load("results/q_3x3.plk")
    policy = make_greedy_policy(agent)
    print_report(f"Q-agent {SIZE}x{SIZE}", evaluate(policy, 10000))