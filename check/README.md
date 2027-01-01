# The second check

These programs were written separately, by a second AI system within the project, to check the theory by other ways than the programs in [code](../code). *That is not an outside review.*

| Program | What it checks |
|---|---|
| [algebra.py](algebra.py) | The step from one thing to one family, and spin, space and time |
| [squares.py](squares.py) | Which squares of the curvature have no form of motion with a negative direction. Only three are left |
| [joined.py](joined.py), [second_reading.py](second_reading.py), [from_the_looks.py](from_the_looks.py) | Whether the looks and the law of gravity are one theory, and which products the whole law can have |
| [reduction.py](reduction.py) | How Einstein's gravity, the swing and the twist come out of the two squares |
| [exact_burst.py](exact_burst.py) | Slant and ripples from the exact equations, against the numbers that were foretold |
| [sentences.py](sentences.py), [sentences_charges.py](sentences_charges.py) | Another list of sentences that could stand in the place of assumption 6, and which charges they give. *The first takes a little more than a minute* |
| [stays.py](stays.py), [stays_gauge.py](stays_gauge.py) | Does the Higgs field survive the burst? Without a grid, and with the carriers of the weak force |
| [phases.py](phases.py) | How uneven the dark matter is at the start |

What they printed is in the files with the same name that end in `.txt`. [shake_again.txt](shake_again.txt) holds nine further runs of `code/shake.py` with other starts and sizes of the box.

The two programs on the Higgs field need to know where the other programs are:

```
cd check
ZERO_AND_ONE=../code python stays_gauge.py
```
