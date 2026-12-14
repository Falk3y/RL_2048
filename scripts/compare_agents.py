from game2048.evaluate import evaluate, print_report
from game2048.agents.agents import random_agent, greedy_agent, priority_agent
from game2048.agents.q_learning import QAgent



if __name__ == "__main__":
    stats = evaluate(random_agent, 10000)
    print_report(f"Random agent", stats)

    stats = evaluate(greedy_agent, 10000)
    print_report(f"Greedy agent", stats)

    stats = evaluate(priority_agent, 10000)
    print_report(f"Priority agent", stats)
