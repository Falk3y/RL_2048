
First real comparission of possible game outcomes using first two algorythmic approaches:

One game stats:

```
Random agent game:
    Score:  796
    Highest tile:  64
    Moves:  104
Greedy agent game:
    Score:  3084
    Highest tile:  256
    Moves:  253
```
Thousand game stats from evaluation.py:

```
Random agent stats
    Iterations:  1000
    Avg score:  1114.128
    Max score:  4300
    Avg moves:  119.328
    Max tile:  512
    Evaluation time: 3.11 s, which gives 3.11 ms per game.
Greedy agent stats
    Iterations:  1000
    Avg score:  2001.148
    Max score:  6764
    Avg moves:  180.146
    Max tile:  512
    Evaluation time: 5.79 s, which gives 5.79 ms per game.
Priority agent stats
    Iterations:  1000
    Avg score:  2588.44
    Max score:  7444
    Avg moves:  228.674
    Max tile:  512
    Evaluation time: 6.00 s, which gives 6.00 ms per game.
```
**Random agent** purely guesses one of the legal moves util game is over.

**Greedy agent** calculates which move give him the biggest amount of points. While there are more then one "best move" it randomly draws one of the best moves.

**Priority agent**


Now after finishing the basic game logic and 3 agents to measure different approaches to playing 2048. It is time to jump into Reinforcement Learning.

For me at the moment (9.12.2026r.) it is something quite new so this is when I will hopefully get a brieth understanding of the topic.

