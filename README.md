# GRUT, Version 1

> **This is the testing branch for Version 1.1.** Nothing here is published, and all of it may still fall. The published Version 1 is on [GRUT_RAI_V1](https://github.com/ryangrvr/GRUT-RAI/tree/GRUT_RAI_V1). [What is being worked on](v1.1/README.md)

[![check](https://github.com/ryangrvr/GRUT-RAI/actions/workflows/check.yml/badge.svg?branch=GRUT_RAI_V1)](https://github.com/ryangrvr/GRUT-RAI/actions/workflows/check.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25857351-193c3b)](https://doi.org/10.5281/zenodo.25857351)

**The Grand Responsive Universe Theory.** *How much of the known world follows if there is only one thing, and it is related to nothing but itself?*

> Two lines are enough to write that down: **0 = 1 − 1** and **1 = 1 × 1 × 1 × …**

![Each look doubles the parts. Up to the fourth look new kinds of things appear. From the fifth on, what is new is space, time and room.](book/textbook_figures/looks.png)

## Start here

| | |
|---|---|
| **[The book](BOOK.pdf)** | **All of it, 81 pages.** The story from the beginning until today in plain words, the tests, the theory in formulas, and how it can grow. [Read it as Markdown](book/GRUT_V1.md) |
| **[The theory in short](THEORY.md)** | What is assumed, what follows, the law in one line, and what is missing |
| **[What it foretells](PREDICTIONS.md)** | Three numbers, and what would refute them |
| **[The programs](code/README.md)** | What each one shows, and to which chapter it belongs |

## What it says

- **One sentence for everything that acts:** what is left over after a circle, times itself. It gives light and the other forces, gravity, the beginning, the dark matter, and the Higgs field
- **Matter and forces from one idea.** With sixteen named assumptions: one family of matter with its charges, the Higgs field, and exactly twelve force carriers
- **Gravity without a built-in constant.** If each place may choose its own unit of length, gravity and the Higgs field can be written as two squares. Einstein's gravity comes out, and the world sets its own scale
- **One origin for the beginning and for dark matter.** The twist of space (torsion) drives inflation, and it also supplies a dark matter candidate that acts only through gravity
- **It fits the sky about as well as the standard theory.** The misfit to the oldest light and the galaxy distances is 600.1, against 600.0, with six numbers adjusted in both

**Three numbers by which it can fail.** *Two numbers are chosen, and these follow. Written down on 31 December 2026 and not to be changed:*

| | GRUT | Measured today |
|---|---|---|
| Kinds of neutrinos, counted by their warmth (N_eff) | **3.07 to 3.13** | 2.99 ± 0.07 |
| Slant of the first pattern (n_s) | 0.963 to 0.975 | 0.968 ± 0.003, with galaxies 0.973 ± 0.003 |
| Long ripples in space (r), tied to the slant | **0.0048** at 0.9705, within 0.0003 | below 0.034 |

## Where it stands

- **It is a working theory on known laws, and not a finished theory of everything**
- **Nothing of its own has been confirmed by measurement**
- **Some measurements lean against it:** constant dark energy by 2.7 to 3.5 sigma, a closed space by about 2 sigma, and its number of neutrinos by 1.1 to 2 sigma. There is also almost no room left for the weight of the neutrinos
- **It does not say** why there are three families of matter, why matter was left over, or the values of its 35 numbers. *With its parts alone no matter would be left over. So a piece is missing*
- **Its numbers do not test all of it.** *The three numbers above follow from the law and the known matter. They do not test how the theory arrives at either*
- **It has had no peer review from outside**

## Check it yourself

You need Python (tested with 3.13) and a C compiler (gcc).

```
git clone --depth 1 -b GRUT_RAI_V1 https://github.com/ryangrvr/GRUT-RAI
cd GRUT-RAI
pip install -r requirements.txt
python tools/fingerprints.py      # are all files those of the release?
cd code && python whole.py        # about a minute on four cores
```

The last lines should say:

```
34 of 34 links hold. Known to fail, and still failing: 1 of 1
The checks themselves: 784 of 784 wrong values caught, ...
```

*`whole.py` checks 34 links of the theory by their numbers. Then it puts 784 wrong values in, one after the other, and has to notice each. It is a test of the chain and not a proof of the theory. GitHub runs the same check by itself after every change.*

**Try it out.** Each program runs by itself and prints what it finds:

| In the folder `code` | What you see |
|---|---|
| `python unfold.py` | How far something unfolds that looks at itself |
| `python reality.py v1` | Twelve measured things, calculated |
| `python map.py v1` | When each part of the world came into play |
| `python shake_numbers.py 1.6` | How the three numbers hang together |
| `python chain.py` | The history in one calculation, and what breaks if the start is changed |

## What is in here

```
BOOK.pdf          the book
THEORY.md         the theory in short
PREDICTIONS.md    what it foretells, and what would refute it
book/             the source of the book and its pictures
code/             every program that the book names, with its results
check/            programs of a second check, written separately within the project
tools/            fingerprints, and how this release was put together
MANIFEST.json     the fingerprint of every file
```

## Take part

**If you find a mistake, [open an issue](https://github.com/ryangrvr/GRUT-RAI/issues/new).** A step that does not follow, a wrong number, a program that does not run: all of it helps. [How to take part](CONTRIBUTING.md) says by which rules the theory may change. The open questions, with what has been tried and what would settle them, are in Part VI of the book.

## Cite it

*D. Ryan Grover, "GRUT: How Everything Came to Be. The Grand Responsive Universe Theory, Version 1", 31 December 2026, [doi.org/10.5281/zenodo.25857351](https://doi.org/10.5281/zenodo.25857351).* The newest version is always at [doi.org/10.5281/zenodo.19803663](https://doi.org/10.5281/zenodo.19803663). See [CITATION.cff](CITATION.cff).

## How it was made

GRUT is a research program on the path toward a theory of everything, directed by D. Ryan Grover. **GRUT-RAI, short for GRUT ResponsiveAI, is its public home.** AI systems did the calculations, the programs, the drafts and the mutual review under this direction. The workshop, with every step and wrong turn that led here, is open in [TestingGRUT](https://github.com/ryangrvr/TestingGRUT).

Earlier forms of GRUT rest on other foundations and are retired. [Where to find them](HISTORY.md).

*The programs are under the [MIT License](LICENSE). The book, its pictures and the other texts are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*
