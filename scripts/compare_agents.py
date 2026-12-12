from game2048.evaluate import evaluate, print_report
from game2048.agents.agents import random_agent, greedy_agent, priority_agent

if __name__ == "__main__":
    stats = evaluate(random_agent, 100000)
    print_report("Random agent", stats)

    stats = evaluate(greedy_agent, 100000)
    print_report("Greedy agent", stats)

    stats = evaluate(priority_agent, 100000)
    print_report("Priority agent", stats)