# GRUT 1.0 comes into this repository

31 December 2026.

## 1. The owner's direction

*In the owner's own words, on 31 December 2026:* **"once you've figured it out here then update the main grut rai repo".** *"Here" is [TestingGRUT](https://github.com/ryangrvr/TestingGRUT), where GRUT 1.0 was built, checked by a second hand, and frozen.*

*Later the same day: on the owner's word "we are publishing tonight" it was first brought up to a draft 1.0.1. Then the owner said:* **"if something is incomplete then it isnt v1 so go ahead and close any loose ends and create from what you have the v1 book".** *So the loose ends were closed, paper and textbook became [one book](GRUT_V1/BOOK.pdf), and this is **Version 1**. The folder is now called [GRUT_V1](GRUT_V1). No number that GRUT foretells has changed. What follows here was written for 1.0 and holds for Version 1 too, except that the folder, the source commit and the number of links are new: see section 5.*

## 2. What was done

| | |
|---|---|
| **New** | The folder GRUT_1.0, *now [GRUT_V1](GRUT_V1). It is made by [one program](GRUT_V1/tools/assemble.py) from one frozen commit of TestingGRUT, for 1.0 `18e0aac3`. [MANIFEST.json](GRUT_V1/MANIFEST.json) has the fingerprint of every file* |
| **Changed** | The top of [README](README.md), and [CURRENT_STATE.json](CURRENT_STATE.json) with the blocks made from it. |
| **Not changed** | Every earlier record, verdict and ruling, the register `provenance/claims.json`, the books, and everything that was sealed. *[HOW_TO_VERIFY](HOW_TO_VERIFY.md) is about the earlier forms only. [How to check GRUT](GRUT_V1/README.md#check-it-yourself) is in its own folder* |

**Checked before it went in:** *in a clean copy, 30 of 30 links hold and 672 of 672 wrong values are caught. The tests of this repository give the same result as before. Nine of them failed already before this change, and I have left them as they were:* `test_expected_red` (4), `test_prereg_immutable` (2), `test_public_numbers` (2), `test_public_doc` (1)

## 3. How it stands to what was here before

**GRUT 1.0 is a new form of the theory. It does not rest on the earlier register, and the register does not vouch for it.**

- **No earlier verdict is overturned.** *They were given for the earlier forms, and they hold there*
- **On gravity the two agree.** *GR-2 found that nothing in the earlier core forces gravity (GRAVITY_UNDERDETERMINED). 1.0 gets gravity only with two assumptions that it names: each place may choose its own yardstick, and the law has the simplest form*
- *The stop on new campaigns of the Level-0 line in this repository stays in force. This page does not lift it*
- *The [older archive "GRUT-v1.0"](release) is something else. It is an earlier form*

## 4. What 1.0 is, and what it is not

- **A working theory on known laws,** with three numbers by which it can fail
- **Not a theory of everything.** *It does not say why there are three families, why matter was left over, or its 35 numbers. With its parts alone no matter would be left over, so a piece is missing*
- **Zero confirmed novel predictions.** *One of its three numbers, the kinds of neutrinos, leans away from today's measurements by 1.1 to 2 sigma*
- *~~It is not on Zenodo. Whether and when it goes there, the owner decides~~* The owner published Version 1 on 31 December 2026: [10.5281/zenodo.25857351](https://doi.org/10.5281/zenodo.25857351)

## 5. Version 1, 31 December 2026

*The dates on this page are the owner's. The commits carry UTC, where it was already 1 January 2027.*

| | |
|---|---|
| **New** | One book instead of a paper and a textbook. *Its last part says what is open and by which rules the theory may change* |
| **Closed** | The carriers of the weak force are in the simulation, and the edge of the window stays. The heat after the burst does no harm. The other sentences that could have stood in the place of assumption 6 are counted. The whole history is calculated with one number of neutrinos, 3.106 |
| **Worse than before** | *The shape of space is 1.9 sigma off and not 1.7, and a changing growth of empty space is at 2.5 sigma and not 2.4. Two tests still had an old number in them* |
| **Not changed** | The three numbers that GRUT foretells, the sixteen assumptions, and the 35 numbers that are put in |
| **Corrected before the deposit** | *The project's researcher read all of it and found four things: a missing package in the list, runs at the edge that were not in the table, a label that was too mild for the changing growth of empty space, and a sentence about earlier publications. All four are corrected. None touches the law or the numbers foretold* |
| **Checked** | *In a fresh environment, with only the packages on the list, 33 of 33 links hold, and 732 of 732 wrong values are caught. The tests of this repository give the same result as before, with the same nine failures* |
