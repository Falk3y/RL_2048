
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
    Avg score:  1112.372
    Max score:  3380
    Avg moves:  119.76
    Max tile:  256
    Evaluation time: 3.09 s, which gives 3.09 ms per game.
Greedy agent stats
    Iterations:  1000
    Avg score:  1987.024
    Max score:  6104
    Avg moves:  179.54
    Max tile:  512
    Evaluation time: 5.64 s, which gives 5.64 ms per game.
```
**Random agent** purely guesses one of the legal moves util game is over.

**Greedy agent** calculates which move give him the biggest amount of points. While there are more then one "best move" it randomly draws one of the best moves.


