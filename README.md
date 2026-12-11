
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

Assuming decay of 0.999 and the minimum of 0.05, the decay from 1 to 0.05 will take around 3000 games. Before agent behaves almost like random agent learning from randominess and after aprox 3000 games it bases on his gained knowledge.

Now it is time to test the implemented Q-learning algotyhm on 2x2 board. First thing to do is to check out previous agents results form 2x2 board to have a valid comparision to our trained model.
```
Random agent stats
    Iterations:  10000
    Avg score:  19.5996
    Max score:  124
    Avg moves:  5.5957
    Max tile:  32
    Evaluation time: 0.65 s, which gives 0.07 ms per game.
Greedy agent stats
    Iterations:  10000
    Avg score:  23.912
    Max score:  132
    Avg moves:  6.2445
    Max tile:  32
    Evaluation time: 0.87 s, which gives 0.09 ms per game.
Priority agent stats
    Iterations:  10000
    Avg score:  26.606
    Max score:  68
    Avg moves:  6.7259
    Max tile:  16
    Evaluation time: 0.79 s, which gives 0.08 ms per game.
```

```
episode   1000 | Average score (last 1000):     20.4 | epsilon: 0.905 | Q Entries: 513
episode   2000 | Average score (last 1000):     22.8 | epsilon: 0.819 | Q Entries: 588
episode   3000 | Average score (last 1000):     23.5 | epsilon: 0.741 | Q Entries: 610
episode   4000 | Average score (last 1000):     26.8 | epsilon: 0.670 | Q Entries: 646
episode   5000 | Average score (last 1000):     27.6 | epsilon: 0.607 | Q Entries: 673
episode   6000 | Average score (last 1000):     29.8 | epsilon: 0.549 | Q Entries: 700
episode   7000 | Average score (last 1000):     31.4 | epsilon: 0.497 | Q Entries: 713
episode   8000 | Average score (last 1000):     34.1 | epsilon: 0.449 | Q Entries: 721
episode   9000 | Average score (last 1000):     37.2 | epsilon: 0.407 | Q Entries: 735
episode  10000 | Average score (last 1000):     37.9 | epsilon: 0.368 | Q Entries: 744
episode  11000 | Average score (last 1000):     40.9 | epsilon: 0.333 | Q Entries: 758
episode  12000 | Average score (last 1000):     42.1 | epsilon: 0.301 | Q Entries: 773
episode  13000 | Average score (last 1000):     42.7 | epsilon: 0.273 | Q Entries: 779
episode  14000 | Average score (last 1000):     44.6 | epsilon: 0.247 | Q Entries: 785
episode  15000 | Average score (last 1000):     46.3 | epsilon: 0.223 | Q Entries: 797
episode  16000 | Average score (last 1000):     48.5 | epsilon: 0.202 | Q Entries: 799
episode  17000 | Average score (last 1000):     50.4 | epsilon: 0.183 | Q Entries: 803
episode  18000 | Average score (last 1000):     50.4 | epsilon: 0.165 | Q Entries: 806
episode  19000 | Average score (last 1000):     50.9 | epsilon: 0.150 | Q Entries: 810
episode  20000 | Average score (last 1000):     53.4 | epsilon: 0.135 | Q Entries: 813
```