# How to take part

**The most useful thing you can do is to find a mistake.**

## Found something wrong?

[Open an issue](https://github.com/ryangrvr/GRUT-RAI/issues/new) and say

1. **where:** page of the book, or program and line
2. **what is wrong,** and what you expect instead
3. **how you know:** a calculation, a source, or what the program printed

If a program does not run, please add your system, your version of Python, and the whole message.

Mistakes that are confirmed are corrected in the open. They go into the list "What we got wrong on the way" in the book, and that list only ever gets longer.

## The rules by which the theory may change

*They are in Part VI of [the book](BOOK.pdf), and they hold for everyone, also for its author.*

1. **First write down what counts as failing, then calculate.** With a date, where others can see it
2. **A number that was foretold is never changed.** If the theory changes, it gets a new number with a new date, and the old one stays beside it
3. **Every new part says what it costs and what it brings.** How many assumptions, how many numbers, and what follows that did not follow before. If it costs more than it brings, it stays out
4. **Every new part must be able to fail.** At least one statement about something that can be measured
5. **What others have found is marked as known,** with the place where it can be read
6. **Mistakes stay visible**
7. **Nothing counts because it is beautiful.** Coincidences between numbers are not reasons

## How versions are counted

- **1.1, 1.2 and so on:** mistakes corrected, calculations made sharper, measurements brought up to date. The sixteen assumptions stay
- **2:** an assumption is added, dropped or derived, or the law changes

## Before you propose a change

```
python tools/fingerprints.py
cd code && python whole.py
```

Both have to pass before your change. After it, `whole.py` has to pass again, and `fingerprints.py` shows exactly which files you have changed.

## What is open

The largest questions are why matter was left over, why there are three families, and why one state stays exactly the same (assumption 6). Part VI of the book says for each what has been tried and what would settle it. It also names three calculations that need no new idea, only work.
