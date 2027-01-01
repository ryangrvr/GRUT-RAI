# Does the Higgs relation stay on its side everywhere?

1 January 2027. *The owner:* "Higgs survival is now our highest priority." *The third reviewer, AInstein, has [reproduced the late collapse](https://github.com/ryangrvr/GRUT-RAI/pull/13) and set the order of the steps.* This page follows it.

**What is asked.** After the burst the swing shakes the Higgs relation. If it is carried over its hill at one place, and that place grows, it ends the world. [The grid](HEAT.md) shows three small boxes. What we can see today held about 10⁷⁴ of them. *(I had written 10⁶⁸. AInstein's 1.6 × 10⁷⁴ is right.)*

**The published forecast, 3.07 to 3.13, stays as it is,** whatever comes out. *The calculation may close the whole window.*

## Step 1. Does such a place grow, or is it pulled back?

The collapse at k = 1.45, seed 3, beat 86, is taken out of the grid as it was before, at beat 75 and 80. Its round average goes into a calculation of its own, along the radius only, with a spacing 30 times finer.

**It is destructive** if its edge moves outward faster than half the speed of light until it has reached three times its first radius, and if that stays so with half the spacing, half the time step, and another depth of the hill behind it. *Otherwise it is pulled back, or not decided.*

*Also measured:* how large and how high a lump has to be at least, and how much energy sits in its slope.

## Step 2. Is the collapse on the grid real?

The same beginning, wave by wave, on a grid of 48, 72 and 96 in the same box, and with half the time step. *Motion like this is chaotic: a late collapse need not come at the same beat.* What counts is whether the edge in k stays where it was, to within 0.1.

## Step 3. What can save a place

- **The loss into top quarks,** with the condition that a pair has to be light enough. *AInstein noticed that my grid had left this condition out*
- **The warmth of these top quarks.** What the relation loses warms them, and warm top quarks give the relation a weight. *Taken as large as it can be: all that is lost is warm at once*
- **The charge** that goes with the loss is kept on the books at its place, as AInstein did it. The balance has to hold to one part in a hundred

## Step 4. How likely is it, anywhere in the world?

Rare places cannot be counted on a grid. But in the beginning the unrest is small and follows chance exactly. So one can say how unlikely a lump of a given height is, and which form it most likely has. **For each k: how many times the usual unrest, ν, does a lump need to become destructive?** The most likely path is looked for over its time and its size.

*Before that, the method has to prove itself where the grid can count too:* in one box of the grid a lump of about ν = 4 to 5 is to be expected. So the k at which ν falls to that has to agree with the edge on the grid, to within 0.15.

Only waves that the swing has really lifted count, and not the unrest of empty space, which the grid shakes along with them. *That one alone would need an age far longer than the world's: it is the known decay of empty space.*

The number of destructive places expected in all that we can see:

| Verdict for one k | if |
|---|---|
| **Safe** | less than 0.05 |
| **Not decided** | between 0.05 and 20, or if another spacing or another form changes the verdict |
| **Deadly** | more than 20 |

## Step 5. What follows for the window

| Verdict | if |
|---|---|
| **The window gets narrower** | some k above 1.13 is safe. *The largest such k gives the new lower end for the neutrinos. It stands beside the old one* |
| **The window is closed at the measured weight of the top quark** | every k above 1.13 is deadly |

If it is closed, one more question: **how light would the top quark have to be to open it again?** It is measured as 172.52 ± 0.33 GeV, with about 0.5 more for what "its weight" means. *If that is more than 3 sigma away, this form of GRUT has fallen. If it is less, GRUT lives only on that condition, and it can be refuted by weighing the top quark.*

## What I expect, said beforehand

*I have thought about it on paper.* A lump has to be about 19 times the usual unrest to be expected once among 10⁷⁸ places. That is a great deal, and the hill behind is not steep. **I expect that the window closes at the measured weight, and that a slightly lighter top quark opens it again,** because then the hill never turns down at all. *If so, GRUT gets something it does not have yet: a statement about the top quark that can refute it soon.* I may be wrong.

---

*Everything below was written after the calculations.* Programs: [lump.c](../code/lump.c), [lump_grow.py](../code/lump_grow.py) ([printed](../code/lump_grow.txt)), [event.py](../code/event.py) ([printed](../code/event.txt)), [rare.py](../code/rare.py), [rare_scan.py](../code/rare_scan.py) ([printed](../code/rare_scan.txt)), [safe_curve.py](../code/safe_curve.py) ([printed](../code/safe_curve.txt)).

## The verdict

> **At the measured weight of the top quark the window is closed.** Every k above 1.13 is deadly: somewhere in what we can see, a place would have fallen and would have ended the world. Safe is only k up to **1.01**.
>
> **It opens again if the top quark weighs less than 172.10 GeV.** Measured is 172.52 ± 0.33, with about 0.5 more for what "its weight" means. *That is 0.7 sigma away.* **By the published line: GRUT lives only on that condition, and it can be refuted by weighing the top quark.**

**What that means for Version 1.** The forecast of 3.07 to 3.13 stays as it was written. *But now it has a condition that nobody had seen: it can hold only if the top quark weighs between about 171.5 and 172.1 GeV.* If it is heavier, there is no window. If it is lighter, nothing holds k back from above any more, and the neutrinos may go down to 3.044.

## Step 1. Such a place grows

**The real event.** At k = 1.45, seed 3, the grid collapsed at beat 86.37. I took its state at beat 75, eleven beats earlier, averaged it round the five highest places, and followed each along its radius with a spacing 33 times finer.

| Place | Height × radius at beat 75 | What becomes of it |
|---|---:|---|
| 1 | 49 | **Falls at beat 86.2,** and spreads |
| 2 | 38 | Pulled back |
| 3 | 39 | Pulled back |
| 4 | 26 | Pulled back |
| 5 | 34 | Pulled back |

*So the collapse is no product of the grid.* A wholly different calculation, without any carriers, finds the same place and nearly the same beat.

- **How large it has to be:** height × radius above about 39. *On paper, for a hill like this, it is √(8/λ) = 40, with λ = 0.005.* The higher a lump, the smaller it may be. At the height of 4 that it had at beat 80, the least radius was 10, and it had 12
- **The energy in its slope** is as large as what it gains behind the hill: 2π²/(λR), about 3900/R in the units of the swing
- **How fast it spreads:** practically with light. *The most likely lumps reach three times their first radius within 3 beats, at 1.02 to 1.06 times the speed of light.* More than one is an error of the grid along the radius, and it gets smaller with finer spacing. With half the spacing, half the step and a deeper floor nothing changes

## Step 3. What can save a place

- **The loss into top quarks,** with its condition, and **their warmth,** taken at once: together they move the border by 0.003 in k. *Next to nothing*
- *Even if ALL the energy of the unrest were warm from the very start, which cannot be, nothing above k = 1.18 would be safe*
- **The charge is on the books now,** and the balance holds to 8 parts in 10,000. *AInstein was right about where it had gone*

## Step 4. How likely

**The method proves itself on the grid.** It expects 0.3 deadly places in one box at k = 1.5, and 18 at k = 1.6. The grid found its edge between 1.45 and 1.65.

| k | Times the usual unrest | Expected in one box | Expected in all that we see |
|---:|---:|---:|---:|
| 0.90 | 25.0 | 10⁻¹²⁷ | 10⁻⁵³ |
| **1.00** | **19.9** | 10⁻⁷⁸ | **0.0001** |
| 1.05 | 17.7 | 10⁻⁶⁰ | 10¹⁴ |
| **1.13** | **14.4** | 10⁻³⁸ | **10³⁶** |
| 1.30 | 8.8 | 10⁻¹¹ | 10⁶⁴ |
| 1.50 | 5.0 | 0.3 | 10⁷⁴ |

*That is why the three boxes looked safe.* Between "safe in a box" and "safe in the world" lies the whole window. Finer spacing, smaller steps, another filter for the waves, no loss, 150 beats: ν changes by a few tenths, and the verdict nowhere.

**In which direction it may be wrong:** I followed the most likely way as chance and the law of small waves give it. *There may be a still more likely one. Then it is worse, and not better.*

## Step 5. The border

| Top quark, GeV | Safe up to k | Neutrinos at least |
|---:|---:|---:|
| **172.52** *(measured)* | 1.01 | **3.155** |
| 172.35 | 1.05 | 3.145 |
| 172.19 | 1.10 | 3.134 |
| **172.10** | **1.13** | **3.129** |
| 172.00 | 1.17 | 3.122 |
| 171.86 | 1.25 | 3.112 |
| 171.70 | 1.35 | 3.101 |
| 171.53 | 1.62 | 3.082 |
| 171.4 and lighter | no border | 3.044 |

*The strong force moves it too:* if it is stronger by one spread, 0.1189, the border at the measured weight is k = 1.11, and at 172.10 it is 1.30.

**So two measurements are tied together that had nothing to do with each other: the weight of the top quark and the number of kinds of neutrinos.** *The heavier the top quark, the more neutrinos GRUT needs.* Measured are 172.52 ± 0.6 and 2.99 ± 0.07. **Taken together, no point of the allowed region comes closer than about 2 sigma.** That is pressure, and no refutation.

*The tie itself is not new.* Others have long used the same hill to limit how the Higgs field may couple after the burst. *What is GRUT's own is only that the same number k also decides the neutrinos.*

## What can be said against it

- The round lump has no carriers, and the other three parts of the relation are not in it. *At the one event that could be compared this changed the beat by 0.2*
- The bend of room by the lump itself is left out. *Behind the hill it is strong, but by then the place has long been spreading*
- The hill is known to two loops, with one number for the third. *That is the 0.5 GeV above, and it is the weakest point.* A weight of the top quark measured to 0.2 GeV would decide it
- **Step 2, the same waves on finer grids, is still running.** *The verdict does not hang on it, since the event has been found without the grid. But it was promised, and it will be added here*

**B/C stands, with zero confirmed novel predictions.**
