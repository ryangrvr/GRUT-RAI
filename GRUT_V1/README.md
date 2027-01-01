# GRUT, Version 1

**Grand Responsive Universe Theory.** *One law, one beginning, a list of what it cannot say, and three numbers by which it can fail.* 31 December 2026.

*The numbers that GRUT foretells were written down earlier the same day and have not been changed. Two drafts, called 1.0 and 1.0.1, came before this version.*

*(Not to be confused with the older `GRUT-v1.0` archive in [release](../release). That is an earlier form of the theory.)*

> **There is nothing but one thing, and it is related to nothing but itself.** *Two lines are enough to write that down:* **0 = 1 − 1** and **1 = 1 × 1 × 1 × …**

| Read | For |
|---|---|
| **[BOOK](BOOK.pdf)** | **All of it in one book:** the story from the beginning until today in plain words, how it was tested, the theory in formulas, and how it can grow. [Source](book/GRUT_V1.md) |
| [THEORY](THEORY.md) | The short form: what is assumed, what follows, the law in one line, what is put in, and what is missing |
| [PREDICTIONS](PREDICTIONS.md) | The three numbers, and what would refute them |
| [code](code), [check](check) | Every program that the book names, and the programs with which a second hand checked it |

## Check it yourself

```
pip install -r requirements.txt      # and a C compiler (gcc)
cd code && python whole.py           # about a minute on four cores
```

*Tested with Python 3.13. The sky fits (`sky_test.py`, `bend.py`, `weaken.py`) fetch the public Planck data the first time. Of the second hand's programs one needs to know where the others are:* `cd check && ZERO_AND_ONE=../code python stays_gauge.py`

*It checks 33 links of the theory by their numbers. Then it puts 732 wrong values in, one after the other, and has to notice each.*

## What it is, and what it is not

- **It is a working theory.** From two lines and sixteen assumptions come one family of matter, its three forces, space, time, gravity, a beginning and the dark matter
- **It is built on known laws.** *Ours is the chain that leads to them, and one narrow window in which it can fail*
- **It does not say** why there are three families, why matter was left over, or its 35 numbers. *With its parts alone no matter would be left over. So a piece is missing*
- **Nothing of its own has been confirmed,** *and some things that it says are under pressure from measurements: a growth of empty space that never changes, a space that is a ball, the weight of all neutrinos together, and their number*
- **No one outside the project has reviewed it.** *It was worked out with AI systems, which calculated, wrote and checked each other, under the direction of the author*

## How it can grow

*Part VI of the book says what is open, what has been tried, and what would settle it.* **A number that was foretold is never changed. What comes later gets a new number, and says what has changed.**

- **1.1, 1.2 and so on:** mistakes corrected, calculations made sharper, measurements brought up to date
- **2:** an assumption is added, dropped or derived, or the law changes

## Where it comes from

*The work is done in [TestingGRUT](https://github.com/ryangrvr/TestingGRUT), with all wrong turns.* This folder is made by [one program](tools/assemble.py) from one frozen commit. [MANIFEST.json](MANIFEST.json) has the fingerprint of every file.
