# Why exactly twelve

1 January 2027. *Version 1 says: "At most 12 of these annihilate a given vector (A6). We checked the maximum over 4000 states."* **Here is a proof, so that nobody has to rely on trying.** *The third reviewer, AInstein, reports a proof as well. I have not seen it, and this one was made without it.*

**What is claimed.** Of the 15 changes that keep the sign, at most 12 leave a state exactly as it is. Twelve do so only if the state lies in one of the two colorless pairs alone.

**The idea.** *If a change does not leave the state alone, it moves it. So count in how many directions the 15 can move a state. What is left over leaves it alone:* 15 less the directions.

The sixteen fall into four kinds: colored and colorless, each once with the weak force and once with its mirror image.

$$(\mathbf3,\mathbf2,\mathbf1)+(\mathbf1,\mathbf2,\mathbf1)+(\bar{\mathbf3},\mathbf1,\mathbf2)+(\mathbf1,\mathbf1,\mathbf2)\quad\text{under}\quad su(3)\oplus su(2)_L\oplus su(2)_R\oplus u(1)$$

1. **One colorless pair alone.** Its states of one size form the sphere $S^3$ in $\mathbb C^2$. One $su(2)$ moves a state in all three directions, and there are no more. **15 − 3 = 12**
2. **Both colorless pairs.** Each $su(2)$ moves its own pair in three directions, independently of the other. At least 6 directions. **At most 9**
3. **Something colored.** Write it as two columns in $\mathbb C^3$, one for each half of the pair. A column that is not zero is moved by color alone over the sphere $S^5$, in five directions. At least 5 directions. **At most 10**
4. Anything else contains case 2 or case 3, and adding a part never makes the directions fewer.

**So 12 is the most, and only case 1 reaches it.** The two colorless pairs are mirror images of each other. Which of them one takes is a name. ∎

*Checked with states drawn by chance in each case* ([twelve_proof.py](../code/twelve_proof.py), [printed](../code/twelve_proof.txt)): 12 in case 1, 9 in case 2, and 8, 6, 5 or fewer in case 3.

**What it is worth.** *It turns "checked" into "proven". It does not say why one state has to stay as it is.* That is still assumption 6. [A reason for it](BRIDGE.md#1-the-blank-page) is there, and no derivation.
