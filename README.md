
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

First important think was to create enviroment class as "gym". Then before creating Q-learning I checked possible states for each interesting board size.
Here is the output of the test located in /tests/state.py:
```
2x2 | after     10 games:        33 different states
2x2 | after    100 games:       151 different states
2x2 | after   1000 games:       282 different states
2x2 | after  10000 games:       372 different states

3x3 | after     10 games:       302 different states
3x3 | after    100 games:      2966 different states
3x3 | after   1000 games:     25328 different states
3x3 | after  10000 games:    162904 different states

4x4 | after     10 games:      1378 different states
4x4 | after    100 games:     11639 different states
4x4 | after   1000 games:    116757 different states
4x4 | after  10000 games:   1129597 different states
```

The output of the test shows that Q board for 2x2 game will have about 1500 entries (372*4).

From the test output we can see that possible states for 4x4 board grows lineary.
Between the 10000 and 1000 games we got 1 012 840 new states for 9000 games which gives about 112 new states per game. Considering values from table random agent does about 120 moves per game on 4x4 board, so about 93% of the states in new game are new.

Thats why I will start of Q-learning for 2x2 board, and then try 3x3

Q(s,a) -> key = (state_to_key(board), action)

Created the Q-learning algorithm and implemented decay_exploration mechanism that lowers the exploration_rate.

Assuming decay of 0.999 and the minimum of 0.05, the decay from 1 to 0.05 will take around 3000 games. Before agent behaves almost like random agent learning from randominess and after aprox 3000 games it bases on his gained knowledge