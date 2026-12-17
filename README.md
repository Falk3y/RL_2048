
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
episode   1000 | Average score (last 1000):     28.0 | epsilon: 0.368 | Q Entries: 531
episode   2000 | Average score (last 1000):     44.7 | epsilon: 0.135 | Q Entries: 599
episode   3000 | Average score (last 1000):     52.5 | epsilon: 0.050 | Q Entries: 625
episode   4000 | Average score (last 1000):     56.2 | epsilon: 0.050 | Q Entries: 634
episode   5000 | Average score (last 1000):     56.1 | epsilon: 0.050 | Q Entries: 644
episode   6000 | Average score (last 1000):     55.0 | epsilon: 0.050 | Q Entries: 651
episode   7000 | Average score (last 1000):     56.2 | epsilon: 0.050 | Q Entries: 656
episode   8000 | Average score (last 1000):     55.8 | epsilon: 0.050 | Q Entries: 664
episode   9000 | Average score (last 1000):     56.1 | epsilon: 0.050 | Q Entries: 674
episode  10000 | Average score (last 1000):     56.7 | epsilon: 0.050 | Q Entries: 677
episode  11000 | Average score (last 1000):     56.6 | epsilon: 0.050 | Q Entries: 682
episode  12000 | Average score (last 1000):     57.2 | epsilon: 0.050 | Q Entries: 684
episode  13000 | Average score (last 1000):     57.9 | epsilon: 0.050 | Q Entries: 690
episode  14000 | Average score (last 1000):     58.9 | epsilon: 0.050 | Q Entries: 696
episode  15000 | Average score (last 1000):     57.7 | epsilon: 0.050 | Q Entries: 698
episode  16000 | Average score (last 1000):     58.8 | epsilon: 0.050 | Q Entries: 701
episode  17000 | Average score (last 1000):     58.8 | epsilon: 0.050 | Q Entries: 710
episode  18000 | Average score (last 1000):     59.0 | epsilon: 0.050 | Q Entries: 711
episode  19000 | Average score (last 1000):     60.4 | epsilon: 0.050 | Q Entries: 716
episode  20000 | Average score (last 1000):     58.9 | epsilon: 0.050 | Q Entries: 721
```

After my personal games on 2x2 board I observedthat on this board size the blocking aspect is randominess of spawning 4 instead of 2 so considering 90% chance of spawning 2 even when we (or agent) do perfect moves we end up in the cap of 64 points in 90% of games what can be shown be the game state:
```
Choose your move [w/s/a/d] or exit [q]: w

    8     4
   16     2

The game is over, your score is:  64
```
To go higher in points we have to be lucky and receive at this point 4 instead of 2 and our score goes instantly to 128 points.

Thats why I pivoted to testing on 3x3 board. After first tests for 1 000 000 games this is what I observed:
- After 1 mln games the Q Entries table stopeed at abount 2,6 mln entries and started slowing down.
- With epison 0.1 we got stuck on 300 points average, which is pretty bad considering these are the results for our classic agents:
```
Random agent stats
    Iterations:  10000
    Avg score:  179.7468
    Max score:  548
    Avg moves:  30.5746
    Max tile:  64
    Evaluation time: 5.85 s, which gives 0.58 ms per game.
Greedy agent stats
    Iterations:  10000
    Avg score:  245.2612
    Max score:  984
    Avg moves:  36.8539
    Max tile:  128
    Evaluation time: 8.62 s, which gives 0.86 ms per game.
Priority agent stats
    Iterations:  10000
    Avg score:  333.0876
    Max score:  1228
    Avg moves:  46.0728
    Max tile:  128
    Evaluation time: 8.84 s, which gives 0.88 ms per game.
```

Here are the full evaluation_q.py results:
```
Loaded Q table, entries: 1006779
random stats
Iterations:  10000
Avg score:  179.4232
Max score:  900
Avg moves:  30.5268
Max tile:  128
Evaluation time: 5.88 s, which gives 0.59 ms per game.

greedy stats
Iterations:  10000
Avg score:  245.3908
Max score:  944
Avg moves:  36.8827
Max tile:  128
Evaluation time: 8.56 s, which gives 0.86 ms per game.

priority stats
Iterations:  10000
Avg score:  334.95
Max score:  1280
Avg moves:  46.2958
Max tile:  128
Evaluation time: 8.85 s, which gives 0.88 ms per game.

Q-agent stats
Iterations:  10000
Avg score:  266.7408
Max score:  952
Avg moves:  39.1885
Max tile:  128
Evaluation time: 14.74 s, which gives 1.47 ms per game.
```

W can see that as we start Q-agent trained on 100 000 games is better than random and greedy agent but still much worse than priority agent.

Before further training interesting fact is that after 100 000 training games while exploration_rate (epsilon) was still on 0.368 average score for 1000 games was about 230. After creating a policy with epsilon = 0 (agent chooses only the best moves) Average score jumped to 266.7. I'm curious how this stats will change with bigger training for
1 milion games.

Now I will train Q-agent on 1 milion games and we will see the difference on evalutaion.

Okay at the end of the training our average score was 307, with epsilon 0,05 and 2,46 milion of Q entires. Let's see how does it look at proper evaluation:

```
Loaded Q table, entries: 2462383
random stats
Iterations:  10000
Avg score:  180.0132
Max score:  900
Avg moves:  30.584
Max tile:  128
Evaluation time: 6.03 s, which gives 0.60 ms per game.

greedy stats
Iterations:  10000
Avg score:  246.0124
Max score:  960
Avg moves:  36.9229
Max tile:  128
Evaluation time: 8.74 s, which gives 0.87 ms per game.

priority stats
Iterations:  10000
Avg score:  335.08
Max score:  1092
Avg moves:  46.3081
Max tile:  128
Evaluation time: 8.99 s, which gives 0.90 ms per game.

Q-agent stats
Iterations:  10000
Avg score:  314.882
Max score:  940
Avg moves:  43.8417
Max tile:  128
Evaluation time: 16.70 s, which gives 1.67 ms per game.
```

After 1 milion training games our q-agent is still worse than priority agent. Stats that were used for this traing were:
learning_rate=0.1, discount_factor=0.95, exploration_rate=1.0 with exploration_decay=0.99999 and exploration_minimum=0.05.

At this point I checked coverage and was shocked, the coverage of states that agent sees is 98.9% so the q-agent does not play randomly and thats why his score is so low but he knows the boards and is just doing bad moves.

Another interesting thing is that pkl file with 2,5 milion entries in q table after 1 milion games is 96 MB file.

Right now I will do new training with discount_factor = 0.99 and will compare the results.

Okay here are the results as previously at the end of the training our average score was 316, so we see a little improvement in score for changed gamma. Honestly I thought that the difference will be bigger, but lets see the output of evaluation:

```
Q-agent stats on 3x3 board:
Iterations:  10000
Avg score:  320.89
Max score:  956
Avg moves:  44.2846
Max tile:  128
Evaluation time: 17.05 s, which gives 1.70 ms per game.
```
The results are a little bit disapointing for me, we can see about 2% increase in the stats.

For the next thing I will add how many times each stated occured and change the learning rate  depending of n (number of visits in this state).

alpha = max(1/N. min)

With constant alpha value starting from 0 each change changes Q by 10% and slowly moves from 0. We changed it to be incremental mean with minimal learning rate of 0.01 which we can describe as the average of 100 previous observation

And as additional information training of 1 milion games is about 0,5h.

After the training with gamma = 0.99 and visit based learning we got last 1000 games score of 383.8. so we already see quite big improvement of over 20%.

![Chart](/results/q_3x3_g099_visits.png)

<img src="/results/q_3x3_g099_visits.png" alt="Schemat" width="500">

And here is the evalutaion:
```
priority stats on 3x3 board:
Iterations:  10000
Avg score:  334.2432
Max score:  1092
Avg moves:  46.2304
Max tile:  128
Evaluation time: 8.86 s, which gives 0.89 ms per game.

Q-agent stats on 3x3 board:
Iterations:  10000
Avg score:  408.6836
Max score:  980
Avg moves:  52.055
Max tile:  128
Evaluation time: 19.95 s, which gives 1.99 ms per game.
```

Our Q-agent finally has beaten the priority agent. The average score is 20% higher and agent started to "outlive" the priority one.

Now I will run the training of another variation of our agent with visit based learning and gamma=0.95 to see how does the stats change, because earlier gamma didn't change much because higher gamma gives an agent "furter vision" and with less acurate Q's it did not give us much.

And that is really interesting, since for gamma=0,95 the stats are even better:
```
Priority stats on 3x3 board:
Iterations:  10000
Avg score:  335.366
Max score:  1176
Avg moves:  46.3035
Max tile:  128
Evaluation time: 8.88 s, which gives 0.89 ms per game.

Q-agent stats on 3x3 board:
Iterations:  10000
Avg score:  425.1224
Max score:  1116
Avg moves:  53.254
Max tile:  128
Evaluation time: 20.44 s, which gives 2.04 ms per game.
```
It is really interesting, because the conclusions I think are, because with higher gamma the model has longer vision it also causes more noise which is even higher in this type of game where we have really high randomness, because of random spawning tiles each move.

Gamma=0.95 gives our model a visibility of around 20 moves which for 50 games average might be enough. And the training is still only for milion games so with bigger training gamma=0.99 may outperform gamma=0.95


Here are the statistics for current state of trainig different configuration on milion games:
```
γ	    α	    Avg score	Avg moves
0.95	0.1	    315.3	    43.9
0.99	0.1	    320.9	    44.3
0.99	1/N	    408.7	    52.1
0.95	1/N	    425.1	    53.3
priority		335	        46.3
```

Now the last thing I want to do for this model configuration is to run one longer training (since both our avg values and q entries were growing) and see also how much value it gives.

After 3 milion games average score was 470 and 3,73 milion Q entries and it was still growing. Lets check this on eval.
```
Priority stats on 3x3 board:
Iterations:  10000
Avg score:  337.3936
Max score:  1172
Avg moves:  46.5173
Max tile:  128
Evaluation time: 9.06 s, which gives 0.91 ms per game.

Q-agent stats on 3x3 board:
Iterations:  10000
Avg score:  513.394
Max score:  1252
Avg moves:  59.8848
Max tile:  128
Evaluation time: 23.50 s, which gives 2.35 ms per game.
```

Avg score gain is another 20%.

Next steps are:
- Find the maximum I can achieve for this Q-learning configuration, by expanding the training games
- Calculate max score for 3x3 board.
- Add a metric to calculate how often model achieves certain tile value
- With growing number of tests and models - I need to create a better way of storing models, evaluations and charts,
- Change play_game to get rid of make_greedy_policy().

After 5 milion games training Q entries got to 4,53 milion. Here are the results:
```
Loaded Q table, entries: 4534959
Priority stats on 3x3 board:
Iterations:  10000
Avg score:  333.2864
Max score:  1176
Avg moves:  46.1221
Max tile:  128
Evaluation time: 8.99 s, which gives 0.90 ms per game.

Q-agent-3M stats on 3x3 board:
Iterations:  10000
Avg score:  514.5824
Max score:  1136
Avg moves:  59.9046
Max tile:  128
Evaluation time: 23.80 s, which gives 2.38 ms per game.

Q-agent-5M stats on 3x3 board:
Iterations:  10000
Avg score:  593.9676
Max score:  1232
Avg moves:  65.6089
Max tile:  128
Evaluation time: 26.29 s, which gives 2.63 ms per game.
```

We can see another 15% increase in avg score 5 milion games plk files with 4,5 milion entries is already 208 MB.

It's already very interesting observing how increasing amount of training games affect the stats and I wonder where the ceiling is. I will now start another 2 milion games training and I hope we will already see the bigger slow, or finally achievieng 256 tile.

525 Avg score start training and 4534959 Q-entries

For 7 milion games we have 5139023 Q-entries.
Here are new another evaluation:
```
Priority stats on 3x3 board:
Iterations:  10000
Avg score:  333.5088
Max score:  1276
Avg moves:  46.1914
Max tile:  128
Percentage of 128:  0.86 %
Evaluation time: 9.01 s, which gives 0.90 ms per game.

Q-agent-1M stats on 3x3 board:
Iterations:  10000
Avg score:  426.9324
Max score:  984
Avg moves:  53.4409
Max tile:  128
Percentage of 128:  5.05%
Evaluation time: 20.95 s, which gives 2.09 ms per game.

Q-agent-3M stats on 3x3 board:
Iterations:  10000
Avg score:  517.3984
Max score:  1200
Avg moves:  60.127
Max tile:  128
Percentage of 128:  19.33%
Evaluation time: 23.74 s, which gives 2.37 ms per game.

Q-agent-5M stats on 3x3 board:
Iterations:  10000
Avg score:  586.932
Max score:  1204
Avg moves:  65.086
Max tile:  128
Percentage of 128:  32.01%
Evaluation time: 25.76 s, which gives 2.58 ms per game.

Q-agent-7M stats on 3x3 board:
Iterations:  10000
Avg score:  651.5448
Max score:  1252
Avg moves:  69.7323
Max tile:  128
Percentage of 128:  43.17 %
Evaluation time: 27.75 s, which gives 2.78 ms per game.
```

We can see that the stats are still growing. Let's start another training to 10 milion games.

Training start:
Avg score - 571
Q Entries - 5139301

Training end:
Avg score - 623
Q entries - 5824033

```
Priority stats on 3x3 board:
Iterations:  10000
Avg score:  336.8032
Max score:  1128
Avg moves:  46.4471
Max tile:  128
Percentage of 128: 1.01%
Evaluation time: 8.87 s, which gives 0.89 ms per game.

Q-agent-1M stats on 3x3 board:
Iterations:  10000
Avg score:  427.88
Max score:  1104
Avg moves:  53.456
Max tile:  128
Percentage of 128: 5.59%
Evaluation time: 42.31 s, which gives 4.23 ms per game.

Q-agent-3M stats on 3x3 board:
Iterations:  10000
Avg score:  511.1232
Max score:  1156
Avg moves:  59.7531
Max tile:  128
Percentage of 128: 18.07%
Evaluation time: 23.42 s, which gives 2.34 ms per game.

Q-agent-5M stats on 3x3 board:
Iterations:  10000
Avg score:  589.9208
Max score:  1212
Avg moves:  65.3326
Max tile:  128
Percentage of 128: 32.35%
Evaluation time: 26.08 s, which gives 2.61 ms per game.

Q-agent-7M stats on 3x3 board:
Iterations:  10000
Avg score:  650.8532
Max score:  1252
Avg moves:  69.7262
Max tile:  128
Percentage of 128: 42.68%
Evaluation time: 28.09 s, which gives 2.81 ms per game.

Q-agent-10M stats on 3x3 board:
Iterations:  10000
Avg score:  725.9916
Max score:  1268
Avg moves:  75.2663
Max tile:  128
Percentage of 128: 54.62%
Evaluation time: 30.70 s, which gives 3.07 ms per game.
```

We can see another 10% in average score with 3 milion more training games. We still did not manage to achieve 256 once, but the percentage of games with 128 tile grows nice as well.

I think today I will spend the last day running the basic Q-agent trainings and hopefully achieve 256 tile which was my goal.

I will run another and hopefully last training to 15 mil games.

Training start 626.8 avg score and 5,8 mil Q-entries.

5 milion games trainig took another 2,5h with 6,6 mil Q-entries. Q tables grow around 100 entires per 1000 games at this moment.
```
Q-agent-7M stats on 3x3 board:
Iterations:  10000
Avg score:  652.7288
Max score:  1252
Avg moves:  69.8488
Max tile:  128
Percentage of 128: 42.71%
Evaluation time: 27.92 s, which gives 2.79 ms per game.

Q-agent-10M stats on 3x3 board:
Iterations:  10000
Avg score:  723.1504
Max score:  1268
Avg moves:  75.0467
Max tile:  128
Percentage of 128: 54.36%
Evaluation time: 30.26 s, which gives 3.03 ms per game.

Q-agent-15M stats on 3x3 board:
Iterations:  10000
Avg score:  810.5304
Max score:  1556
Avg moves:  81.4336
Max tile:  128
Percentage of 128: 65.95%
Evaluation time: 32.40 s, which gives 3.24 ms per game.
```

Another 8% growth in average score, but I think we should go further since our bigger training does not teach me anything and it is just a matter of compute power. But it was really interesting to see how far the training go with contant upgrade in stats. I honestly did not expect it to be so far (and I still don't know where the ceiling is).

I have really good database for monitoring upgrading the 3x3 agent, before I try training 4x4 model. In the current situation I cannot imagine it considering how compute heavy 3x3 board already is.

The most interesting thing for me when I think about jumping from 3x3 board to 4x4 board is how much of a different game it is. On 3x3 board randominess is really big and it is really hard to achieve max tile of 256 even when I play on my phone. On the other hand the 4x4 board minimalise it and achieving 2048 is really easy. I personally currently have a game on 4x4 board with 32768 max tile and score of 678112 so later we will see if our agent could achieve that score.

And I remind that this was the first test on priority agent on 4x4 board:
```
Priority agent stats
    Iterations:  1000
    Avg score:  2588.44
    Max score:  7444
    Avg moves:  228.674
    Max tile:  512
    Evaluation time: 6.00 s, which gives 6.00 ms per game.
```

Oh yeah!! I randomly ran Q_agent_15M eval once more and I go 256 Max Tile !!!

```
Q-agent-15M stats on 3x3 board:
Iterations:  10000
Avg score:  816.2388
Max score:  1760
Avg moves:  81.8289
Max tile:  256
Percentage of 128: 67.02%
Evaluation time: 18.16 s, which gives 1.82 ms per game.
```

At this moment I think it is a good time to train another model. Next at my list is afterstates agent which I think is perfect in this scenerio, considering the amount of randominess the game have.


I started first training of Afterstates model on 1 milion games. For the first run I set exploration decay very high 0.99999 the same I used for training QAgent.

After 1 milion training games for Afterstates agent here are the results:
```
Loaded Q table, entries: 2472932
Loaded V table, entries: 1154819

Priority stats on 3x3 board:
Iterations:  10000
Avg score:  337.0668
Max score:  1156
Avg moves:  46.4889
Max tile:  128
Percentage of 128: 1.00%
Evaluation time: 8.97 s, which gives 0.90 ms per game.

Q-agent-1M stats on 3x3 board:
Iterations:  10000
Avg score:  414.684
Max score:  1128
Avg moves:  52.6867
Max tile:  128
Percentage of 128: 2.17%
Evaluation time: 12.34 s, which gives 1.23 ms per game.

Afterstates-1M stats on 3x3 board:
Iterations:  10000
Avg score:  731.4044
Max score:  1272
Avg moves:  76.8096
Max tile:  128
Percentage of 128: 46.07%
Evaluation time: 20.13 s, which gives 2.01 ms per game.
```

We can see that Afterstates agent on 1 mln training games is almost as good as QAgent with 15 milion trainig. 

The Afterstats agent trainig is almost twice as long as QAgent.

Since Afterstate agent has less noise we can try setting higher discount factora (gamma) and see the difference.

3M games:
```
Loaded V table, entries: 1654647

Afterstates-3M stats on 3x3 board:
Iterations:  10000
Avg score:  1132.2412
Max score:  2240
Avg moves:  103.8328
Max tile:  256
Percentage of 128: 71.20%
Percentage of 256: 12.99%
Evaluation time: 27.67 s, which gives 2.77 ms per game.
```

5M games training:
```
Loaded V table, entries: 2057906

Afterstates-5M stats on 3x3 board:
Iterations:  10000
Avg score:  1563.2652
Max score:  2356
Avg moves:  129.4858
Max tile:  256
Percentage of 128: 37.39%
Percentage of 256: 52.36%
Evaluation time: 37.86 s, which gives 3.79 ms per game.
```

At this point I think we are done grinding on 3x3 board, since the training of Afterstates agent takes much more time. I am very surprised by the values we were able to receive.
Before going further to 4x4 board I need to optimize the training on 3x3 board as much as i can.

First thing was to create a canonical form of the board, which ables to write 8 boards at the same time.
```
Loaded V table, entries: 289090

Afterstates-1M-canon stats on 3x3 board:
Iterations:  10000
Avg score:  1138.1496
Max score:  2148
Avg moves:  107.3973
Max tile:  256
Percentage of 128: 90.25%
Percentage of 256: 1.58%
Evaluation time: 39.71 s, which gives 3.97 ms per game.
```

## Agent stats (3x3, 10 000 games evaluation, ε=0)
| Agent        | Training| γ    | α        | Avg score | Avg moves | % games 128  |
|--------------|---------|------|----------|-----------|-----------|--------------|
| Priority     | –       | –    | –        | 335       | 46.3      | ~1%          |
| Q            | 1M      | 0.99 | 0.1      | 320.9     | 44.3      | –            |
| Q            | 1M      | 0.95 | 1/N      | 425.1     | 53.3      | ~5%          |
| Q            | 5M      | 0.95 | 1/N      | ~590      | 65.3      | ~32%         |
| Q            | 15M     | 0.95 | 1/N      | ~813      | 81.6      | ~66%         |
| Afterstates  | 1M      | 0.95 | 1/N      | ~731      | 76.8      | ~46%         |
| Afterstates  | 1M      | 0.99 | 1/N      | ~761      | 78.6      | ~53%         |
| Afterstates  | 3M      | 0.99 | 1/N      | ~1132     | 103.8     | ~71%         |
| Afterstates  | 5M      | 0.99 | 1/N      | ~1563     | 129.4     | 52% of 256   |
| AS with canon| 1M      | 0.99 | 1/N      | ~1138     | 107.4     | 90%          |


