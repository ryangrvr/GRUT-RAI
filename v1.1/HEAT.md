# The heat

1 January 2027. *The owner, with the third reviewer, AInstein:* "Proceed with the Version 1.1 heat calculation. Include hypercharge, weak gauge fields, top-quark energy transfer and thermalization. Follow the energy continuously from inflation through reheating. Recalculate the Higgs survival boundary and resulting neutrino radiation count. Preserve the original 3.07–3.13 forecast alongside any refinement. Feed the resulting thermal history back into the crossing calculation."

**What hangs on it.** After the burst the swing shakes the Higgs relation. If it meets the swing too strongly, it is carried over its hill, and there is no world. The number k says how strongly. Version 1 found that k may be at most 1.5 to 1.6, and with it the number of kinds of neutrinos is at least 3.083 to 3.089, or 3.07 with a lighter top quark.

**What can be gained, said beforehand:** only the lower end can move, and only by some thousandths. *That is far less than anyone can measure today. It makes the foundation firmer, and it is no new test.*

**The published forecast, 3.07 to 3.13, stays as it is,** whatever comes out here.

## Question 1. Where is the edge, with all carriers on the grid?

*New: electricity.* The grid of Version 1 had the three carriers of the weak force. Now the fourth one is added, which belongs to y. The same grid, the same beginnings, three seeds each, once without and once with it, until 60 beats instead of 25.

*The top quark.* It cannot be put on a grid of waves, because no two of its kind can be in the same state. *So nothing on the grid can measure its loss, and I do not pretend that.* I bracket it: no loss, the loss of Version 1 (0.02 per beat), and two and a half times as much (0.05). The last is more than the known rate gives when the relation swings fastest.

**The edge** is between the largest k at which all three seeds stay and the smallest at which all three fall.

| Verdict | if |
|---|---|
| **Version 1 stands** | the edge with everything lies between 1.4 and 1.7 |
| **The lower end moves** | it lies between 1.13 and 1.4, or between 1.7 and 1.8. *Then the new number stands beside the old one* |
| **The published range is wrong at its lower end** | it lies above 1.8 |
| **There is no window left** | it lies below 1.13. *Then this form of GRUT falls* |

*Before that, the new part has to prove itself:* with the electric strength set to zero it has to give the old result, each place has to give out as much as its charge says, to one part in a hundred, and a small electric wave alone has to move with the speed of light, to one part in a hundred.

## Question 2. From the last beat on the grid to an even warmth

The energy is followed without a break: first the swing alone, as on the grid, and then its decay into Higgs pairs and dark waves, with light and matter growing warm from it. *In the decay the known effects are taken along: that a Higgs pair is made more easily where there are some already, and that a warm Higgs weighs something.*

| Verdict | if |
|---|---|
| **The formula of Version 1 stands** | the heat is within 30 of 100 of 3 to 5 × 10¹⁰ GeV, and the surplus of neutrinos within 2 of 100 of 2.86/(1 − 6k)² |
| **It needs a correction** | otherwise. *Then the corrected number stands beside the old one* |

## Question 3. Back to the crossing

With the heat of Version 1 for k = 1.13, 1.3 and 1.6. Every edge is calculated by itself for each of the 400 values of e, and not drawn through eight of them. **The lines stay as they were published: at least 95 of 100 crosses, 50 to 95 is luck, below 50 does not.** Rules a to d, and three to eight times as well. Counts are given without rounding.

*I know already that the third reviewer finds 96 of 100 for rule c at k = 1.3. I have not calculated it myself yet.* **If c comes over the line for all three k, then the gap can be crossed with a rule that is in the book, and no new assumption is needed for it.** If only for some of them, it hangs on k, and I say so.

## A number in the book that does not fit

*Found while preparing this.* Version 1 says that e is at least about 75, and that the slant is at most 0.975. **But e = 75 gives 0.9755.** For 0.975 it would have to be e = 76. *The ceiling is no law of the theory: e is free, and the range is what the measurements leave of it.* The third reviewer names 0.97617. *I do not have their files, and so I cannot say yet with which numbers that comes out.* This goes on the list of small things for 1.1.

---

*Everything below was written after the calculations.* Programs: [heat_flow.py](../code/heat_flow.py) ([printed](../code/heat_flow.txt)), [crossing_heat.py](../code/crossing_heat.py) ([printed](../code/crossing_heat.txt)), [crossing_share.py](../code/crossing_share.py) ([printed](../code/crossing_share.txt)).

## Question 1: by the published line Version 1 stands, but on weaker feet than it says

Programs: [shake_all.c](../code/shake_all.c), [heat_scan.py](../code/heat_scan.py) ([printed](../code/heat_scan.txt)), [heat_more.py](../code/heat_more.py) ([printed](../code/heat_more.txt)), [top_rate.py](../code/top_rate.py) ([printed](../code/top_rate.txt)), [grid_wave.py](../code/grid_wave.py) ([printed](../code/grid_wave.txt)).

*The new grid has proven itself:* with electricity switched off it gives the old result to the last digit, the charges balance to five parts in a thousand, and a small electric wave moves with 1.002 times the speed of light. *The first time it did not pass: the energy of the wave was printed wrongly, by one power of the size. The old program prints the same wrong number. The book does not use it.*

**The edge, after 60 beats, three seeds each:**

| On the grid | All three stay up to | All three fall from |
|---|---:|---:|
| Weak force only | 1.40 | 1.55 |
| and electricity | 1.40 | 1.60 |
| and a loss of 0.02 per beat into top quarks *(Version 1)* | 1.55 | 1.70 |
| and a loss of 0.05 *(more than is known)* | 1.70 | above 1.8 |
| **and the loss as it really is at each moment** *(added afterwards)* | **1.45** | **1.65** |
| *the same on the finer, larger grid, two seeds* | *1.50* | *1.60* |
| *the same for 150 beats* | *1.40* | *not below 1.5* |

**Verdict:** the edge with everything lies between 1.4 and 1.7. *That is the published line for "Version 1 stands".* With it the lower end for the neutrinos is **3.080 to 3.096** at the measured weight of the top quark. The book says 3.083 to 3.089. **The published forecast, 3.07 to 3.13, is not touched.**

- **Electricity changes little.** It moves the edge up by at most 0.05
- **The loss into top quarks was too large in Version 1.** *The book takes 0.02 per beat. The known rate, along the swing, is 0.010 in the first beats and then falls to 0.003.* With so little the edge lies lower
- **Time matters.** Version 1 had followed the gauge fields for 25 beats. *At k = 1.45 one of three falls only after 86 beats, at k = 1.5 another one after 91.* So the edge creeps down. The unrest itself dies away, from 0.50 at 60 beats to 0.27 at 150

### What is not decided, and it is serious

**If a single place in the whole world falls over the hill, it eats the rest.** *[Others have shown that such places are deadly.](https://arxiv.org/abs/1505.04825)* My three seeds are three small boxes. At the end of the burst, what we see today held ~~something like 10⁶⁸~~ *about 10⁷⁴* of them. **So "three of three stay" is not enough. It would have to stay in all of them.**

*Neither the book nor I have calculated that.* It can only make the edge lower. At k = 1.3 the neutrinos would be 3.106, and below k = 1.13 there is no window left: then this form of GRUT falls. **This is now the most important open question about the beginning.** *[Calculated since:](SAFE.md) at the measured weight of the top quark the window is closed.*

*Two things can help, and both have to be calculated:* a place that falls has to be large enough, or it is pulled back. And the heat, when it comes, closes the hill.

## Question 2: the formula of Version 1 stands

| k | Kinds of neutrinos, book | Followed without a break | Heat when swing and warmth are equal |
|---:|---:|---:|---:|
| 1.13 | 3.1295 | 3.1295 | 2.2 × 10¹⁰ GeV |
| 1.3 | 3.1058 | 3.1058 | 2.6 × 10¹⁰ GeV |
| 1.5 | 3.0886 | 3.0886 | 3.0 × 10¹⁰ GeV |
| 1.6 | 3.0826 | 3.0826 | 3.2 × 10¹⁰ GeV |

- **The surplus of neutrinos is the same to all digits shown.** *That is no luck:* light and dark waves come from the same swing in the same share at every moment, and thin out alike. What could have changed it, that pairs are made more easily where there are some already and that a warm Higgs weighs something, does next to nothing, because the swing weighs so much more than the warmth
- **The heat is lower by a third than the formula says, and within the published line.** *It is a question of what one calls "the heat":* there is no single moment
- **The slant moves by +0.0002.** We see 0.24 steps more of the burst than by the formula. *That is less than the book claims to know*

## Question 3: rule c lies on the line, and not clearly above it

Not curved today, of 400 values of e:

| Rule | k = 1.13 | k = 1.3 | k = 1.6 |
|---|---:|---:|---:|
| a. One more | 0 | 0 | 0 |
| b. Like an edge | 0 | 0 | 0 |
| **c. Like a room** | **382** | **388** | **378** |
| d. Twice, and three, four … eight times | 400 | 400 | 400 |
| *The line of 95 of 100* | *380* | *380* | *380* |

**By the letter of the published line: c crosses for k = 1.13 and 1.3, and not for 1.6. "If only for some of them, it hangs on k, and I say so."**

**But it does not hang on k. It hangs on luck.** *400 points scatter by about four.* Calculated without that luck, the share is **95.6 of 100 for all three.** With the wrong heat that I had used at first it would be 95.1. So the heat changes almost nothing, and the 93 and the 96 that were on the table were both scatter.

**What follows:**
- **A rule that is in the book can cross the gap, without a seventeenth assumption.** *The third reviewer was right to ask for this.* In about 1 of 23 cases it ends in a world that is curved today
- **The line of 95 was mine, and nothing in nature says 95.** *The share lies so close to it that "crosses" and "luck" are only words here*
- **Doubling is not needed, and it is not singled out.** Every rule whose steps grow by a fixed factor up to eight works. *It stays out of Version 2 until there is a reason for it*
- **One thing speaks against c:** *the book says that relations go with the edge, and c counts the whole room. The edge itself, rule b, fails in all 400 cases.* Whoever takes c has to say why the room counts here

*The edge itself has now been found in three ways:* b = −132.458 at e = 75.
