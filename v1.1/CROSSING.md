# Crossing the gap

1 January 2027. *[The bridge](BRIDGE.md) ends at a gap.* The sixth look gives a world that can hold 6 yes-or-no questions. The first world that lasts under our law has to hold about 3 × 10¹¹. Is there a way from the one to the other that uses only what GRUT has already?

**What a way has to do:**
- It starts at 6 questions and uses a rule that is in the book, or one sentence more. *If it needs the sentence, I say so*
- It arrives at a world that lasts
- **That world is not strongly curved today.** *The share of curvature has to be below 0.0015. Just at the edge it would be 0.77*
- It does not clash with what is measured about empty space

## Way 1. The second reviewer's

*Word for word:* "the number of unused questions at the start must be large enough that the twelve forces can act for the full duration of the burst without writing every page. The minimal such number is the quantity to compute. Gate: if the minimal number is ≤ 10² and the resulting curvature share is < 0.01, the gap is crossed by the existing capacity rule. If the minimal number is ≥ 10¹⁰ or the curvature share remains > 0.1, the capacity rule does not cross the gap and the silence stands."

*What I expect:* the pages need only some hundreds of questions. But the world has to last as well, and for that the law demands 3 × 10¹¹. So the gate says no.

## Way 2. Let the count of questions choose

A world with n questions has 2ⁿ states. There are two ways to read that as a chance, and both are known from elsewhere:

- **A blank page is one state out of 2ⁿ.** *Each question more halves the chance.* This is the rule of Vilenkin, 1982
- **Each state counts the same, and large worlds have more of them.** *Each question more doubles the chance.* This is the rule of Hartle and Hawking, 1983

For both: which world that never falls back is the most likely one, and how curved is it today?

## Way 3. Let it grow by a rule, and take the first world that lasts

| Rule | Where it comes from | Questions |
|---|---|---|
| **a** | Each look adds one question *(the book, sixth look)* | 6, 7, 8 … |
| **b** | One, times itself, without end: what is new at each step *(the book, "2, 6, 12, 20 different products")*. It grows like an edge | 6, 12, 20 … m(m+1) |
| **c** | The same, all products together. It grows like a room | 2, 8, 20 … m(m+1)(m+2)/3 |
| **d** | The whole, times itself: two copies, and every question is there twice. *This is a new reading of 1 = 1 × 1 and not in the book* | 6, 12, 24 … |

I let each rule run for 400 values of the mixed piece e between 75 and 140, and look at the first world that never falls back.

| | |
|---|---|
| **The rule crosses the gap** | if in at least 95 of 100 cases the curvature today is below 0.0015 |
| **It is a matter of luck** | between 50 and 95 |
| **It does not cross** | below 50 |

*On paper I expect:* a and b do not cross, c is close to the line, d crosses.

## Way 4. Does it go on by itself, once it runs?

I had asked at the end of the bridge whether the number of looks is the height of the hill. While the swing rolls, a world can hold more and more. **Does the law itself say how much, and does it stop?** Checked: whether what rolls away is exactly what the room gains *(known as the first law of horizons)*, and how many questions are added from the first moment until rest.

| | |
|---|---|
| **The law carries the count from there on** | if the two are equal to one part in a thousand along the whole burst, and the count stands still at rest. *Then nothing changes in the slow growth of empty space* |
| **It clashes** | if the count has to go on at rest |

**What none of this can show:** that such a growth really happened. *A way is only a way. If one is found, I say what it costs and what could refute it.*

---

*Everything below was written after the calculation.* Program: [crossing.py](../code/crossing.py) ([what it printed](../code/crossing.txt), [the edges](../code/crossing_edges.json)). *The thin margin at the edge was calculated again a thousand times more tightly. It stays the same to six digits.*

## The verdict

**Corrected later the same day, after a third reviewer, AInstein, had calculated it again:**

- *"In all 400,000 cases" was wrong.* **The doubling fails in 4 of them.** My program had rounded 99.999 to 100.00. Example: from 559 questions, with e = 83.308
- *The calculation does not single out doubling.* **Three, four, five, six and seven times work as well,** from six in all 400 cases
- *I had used a heat of 10¹⁵ GeV. Version 1 itself says about 4 × 10¹⁰.* With that, rule c may come over the line of 95. **So the verdicts on c and d below are open again.** They were decided anew in [the heat calculation](HEAT.md#question-3-rule-c-lies-on-the-line-and-not-clearly-above-it): **c lies on the line, with 95.6 of 100, and doubling is neither needed nor singled out**

| Way | Verdict |
|---|---|
| **1. The second reviewer's** | **The silence stands,** by their own gate. *The pages need only 48 to 212 questions. But the world has to last as well, and for that it takes 2.8 to 3.6 × 10¹¹* |
| **2. Let the count choose** | **Does not cross, in neither reading.** *Both take a world just at an edge, with a curvature share of 0.77 today* |
| **3a. One look, one question** | **Does not cross.** 0 of 100 |
| **3b. One times itself, like an edge** | **Does not cross.** 0 of 100 |
| **3c. One times itself, like a room** | **A matter of luck.** 93 of 100 |
| **3d. The whole, times itself** | **Crosses.** 100 of 100 |
| **4. Does it go on by itself?** | **Yes. From the first world that lasts, the law carries the count alone, until today, and then it stands still** |

> **The gap can be crossed, but not with what is in Version 1. It takes one sentence more: the world does not add to itself one question at a time, it takes itself as a whole, twice.** *And once a world lasts, nothing more is needed. What rolls away is what the room gains.*

## 1. One count, from the sixth look until today

What a world can hold, at each time, with e = 100:

| When | Yes-or-no questions |
|---|---:|
| After the sixth look | 6 |
| *The gap* | |
| The first world that lasts | 3 × 10¹¹ |
| The patterns in the oldest light are made | 3 × 10¹² |
| The first heat | 3 × 10¹⁴ |
| Things become heavy | 5 × 10⁶⁵ |
| Atoms | 6 × 10¹¹³ |
| Today | 3 × 10¹²² |
| At rest. *There it stands still* | 5 × 10¹²² |

**That answers the question at the end of the bridge.** The number of looks need not push the swing. *The law does it already:* along the whole burst, what rolls away and what the room gains are equal to one part in a hundred thousand. *That is known as the first law of horizons, and it is the sentence of the book "what matter weighs, the room has to give", seen from the other side.* And because the count ends at rest, the growth of empty space stays as constant as Version 1 says. *There is no clash, and no help either: the measurements that lean against a constant growth still do.*

## 2. Why small steps fail

*The world falls back or lasts on a very thin edge.* A world that lies above it by less than 4 to 47 millionths of itself lasts, but it is strongly curved today. **With small steps the first world that lasts always lies in that thin strip.** With one question more each time it would miss by some millions of questions. With large steps one jumps over the strip.

*And the lucky and the unlucky choice end alike.* If each question more halves the chance, the world sits at the lower edge. If it doubles the chance, it sits at the upper one. **Both known rules for the beginning, that of Vilenkin and that of Hartle and Hawking, give with our law a world that is strongly curved today.** *That the second one does not favor long bursts [is known.](https://arxiv.org/abs/0803.1663) So neither can be our beginning, if the world has to last, our law holds, and nothing else is weighed in. Hartle, Hawking and Hertog do weigh in something else, the larger room after a long burst. That I have not calculated.*

## 3. The whole, times itself

From 6 questions it takes 36 steps to 4 × 10¹¹. **The 36 means nothing.** From other beginnings between 1 and 1000 it works as well, ~~in all 400,000 cases~~ *in 399,996 of 400,000*. *It works because the worlds that last reach over a factor of about eight, and a step of two cannot jump over that.*

**Is there a reason for it?** *Found only afterwards, and so it does not count as a derivation.* The book says: "For each thing that it wants to tell apart, it needs one question that is surely unused." If a world wants to recognize not one thing but *all of itself*, it needs as many unused questions again as it has. That doubles them. **So the sentence would be: after the sixth look the world recognizes itself as a whole.**

**What it costs, and what speaks against it:**

- **It is a new assumption.** By the rules of the book that makes a Version 2 and not a 1.1
- **It is not a law of motion.** *All the small worlds on the way fall back together. What keeps count from one to the next, I cannot say*
- **The rules that are in the book fail,** the edge as well as the single look. *I had hoped for the edge, because there relations are counted*
- **It foretells nothing of its own.** *Every long burst gives a world without visible curvature*

**What would refute it:** any curvature of space that is measured, of either sign.

## 4. What follows for the plan

*For 1.1:* the table in section 1 can go in, and with it the reason for assumption 10. Both need no new assumption, and both make Version 1 clearer. **The crossing itself belongs to Version 2, if it gets a reason of its own.** Until then it stands here.

**B/C stands, with zero confirmed novel predictions.**
