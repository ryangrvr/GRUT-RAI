# GRUT 1.1 reviewer note • Heat before doubling
1 January 2027 | Internal replication and exploratory sensitivity checks

**Decision.** Do the heat calculation first. The published V1 forecasts remain frozen. The original 400-point test on the testing branch still has the verdict it had under its original inputs. The larger claim that a new doubling postulate is required is unsupported by that test.

## What changes the verdict

The [test](https://github.com/ryangrvr/GRUT-RAI/blob/testing_v1.1/v1.1/CROSSING.md) sets a threshold of at least 95% of 400 uniformly spaced values of e from 75 to 140, with curvature magnitude below 0.0015. The code interpolates eight calculated boundaries. The original temperature argument to burst is 10^15 GeV. The V1 world function calculates its own visible temperature. The audit changes that argument with the matching value for each e and k before solving for the four edges. The history, threshold, growth rules and interpolation are otherwise unchanged. This is a test of the input dependence, without a new thermalization model.

| Matching input | Room passes out of 400 | Out of 4,000 | Out of 40,000 | Continuous uniform e share |
|---|---:|---:|---:|---:|
| Original | 372 | 3,777 | 38,036 | 95.139% |
| V1 k = 1.13 | 384 | 3,807 | 38,245 | 95.609% |
| V1 k = 1.30 | 384 | 3,843 | 38,253 | 95.601% |
| V1 k = 1.60 | 382 | 3,839 | 38,236 | 95.591% |
| V1 k = 1.80 | 376 | 3,842 | 38,231 | 95.587% |

The last four rows and all columns after the first count are exploratory. At k = 1.30 the V1 temperatures span 3.64 to 4.33 times 10^10 GeV at the eight knots. At k = 1.80 Higgs survival is especially sensitive to the top mass. The table tests the crossing calculation only. The sampled values need not all be viable V1 cosmologies.

The unit and edge rules score zero and doubling from six passes every grid in the table. For the continuous column, write L(e) for the lower survival edge and F(e) for its flat counterpart. For each consecutive pair of room counts q_prev and q, add the length where q_prev < L(e) and F(e) <= q. The upper flat boundary is inactive here. The calculation inverts the same monotone interpolants and divides total length by 65. Uniform e is a sampling convention. No probability law for creation has been derived. More samples do not remove errors in the eight underlying knots or in the thermal history. In the supplied room sequence 2, 8, 20, ... six is skipped. Starting explicitly at six and taking the next room count eight gives identical threshold results. How that first step arises remains a separate question.

## Why the word “always” fails

For starts 1 through 1,000 the original scoring interpolation accepts 399,996 of 400,000 and prints 100.00%. Directly re-solving the four flagged cases clears starts 559 and 561. Starts 327 and 654 reach the same failing count. This audit did not re-integrate all 400,000 cases, so there is no exact total of direct successes here.

At e = 120.28822055137844, the count 327 × 2^29 collapses. Its successor 351,113,576,448 is above the lower survival threshold of about 351,112,815,501 but below the flat threshold of about 351,115,238,628. The original code gives curvature magnitude 0.10476. Two tighter solvers agree near 0.10481035 with the branch convention. The code uses the longest accelerated interval instead of total expansion to the end of inflation. Including the first 0.80119 e-folds gives 0.02111, which also fails. The use of total versus accelerated expansion should be settled before relying on the narrow edge. These are model diagnostics, not measured curvatures.

A step smaller than the width ratio of the survival window can guarantee that a count lands somewhere inside the window, while still landing inside its curved strip. From the specified start six, factors 3, 4, 5, 6 and 7 also passed 400/400 on the original interpolation. These are controls, not additional proposals. The score does not select two uniquely. A successful sequence still needs a physical mechanism carrying information between collapsed attempts.

## Heat test to specify before a new production run

1. Retain the published 3.07 to 3.13 radiation forecast. Report any refined interval separately. Keep the lower k bound inherited from data distinct from the upper bound to be calculated from Higgs survival.
2. First reproduce the V1 k = 1.3 control and an escaping control at the central top mass. State how survival, escape and an inconclusive time cutoff will be distinguished. Fix couplings, top masses, seeds, volumes, resolutions, stopping rules and the required numerical errors in advance.
3. Include hypercharge alongside weak gauge fields. Track the energy transferred to top quarks and their feedback. Identify what is modeled phenomenologically. Test gauge constraints and energy balance including expansion. Account for the interval from the lattice endpoint to a thermal bath and vary the matching time.
4. For constant partial widths and two freely redshifting radiation components starting empty, d(a^4 rho_i)/dt = a^4 Gamma_i rho_chi. The final dark-to-visible energy ratio then equals Gamma_dark/Gamma_visible for any common decay history. Smoothing reheating alone cannot narrow the count under these assumptions. Check for changes to the energy partition, visible entropy or viable k range and report null results.
5. Use total energy to determine expansion and visible entropy for temperature matching. Recompute the initial curvature boundaries with that same history, including the early expansion before the longest accelerated interval. Re-solve near-threshold cases directly. Quote counts and unresolved cases before rounding. A narrower physical interval needs stability under numerical and modeling uncertainty. A numerical change alone does not meet that goal.

The count in the history table at 10^15 GeV needs a named epoch. At V1 reheating the visible temperature is far lower. Do not use a radiation-only density at an earlier epoch still dominated by the oscillating field. The horizon identity is conditional on an expanding solution. It does not establish a transition from six questions to such a solution.

## Reproduce

The original Python programs, crossing output and eight knots are from [testing_v1.1](https://github.com/ryangrvr/GRUT-RAI/tree/testing_v1.1/code). These files are included with the project license. The two V1 thermal source files also matched the user's release. Use Python 3.12 with NumPy, SciPy and SymPy. From the extracted directory run

    OPENBLAS_NUM_THREADS=1 python audit.py
    python continuous.py
    python direct.py
    python fine.py

The scripts respectively regenerate alternative edge tables and grid scores, integrate the interpolation intervals, check the four flagged cases, and test the counterexample with LSODA and DOP853. Corresponding reference logs are audit.log, continuous.log, direct.log and solvers.log. The original branch and the book were left unchanged.
