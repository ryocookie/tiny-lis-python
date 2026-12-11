# Tiny LIS

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/ryocookie/tiny-lis-python/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/ryocookie/tiny-lis-python/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Shortest Python solution for the Longest Increasing Subsequence (strictly
increasing) problem: `main.py` is 233 bytes.

`main.py` (Python 3.13, standard library only) reads `/input/<id>.in` and
writes the LIS length for each test case to `/output/<id>.out`, one per line.

Algorithm: patience sorting with `bisect` — O(N log N) per case. The tails
array `d` holds the smallest possible tail of an increasing subsequence of
each length. For each `x`, `bisect(d, x-1)` (i.e. `bisect_right`) finds the
first tail `>= x` for integer input, which is exactly the `bisect_left`
position needed for a strictly increasing subsequence, and the slice
assignment `d[j:j+1] = x,` replaces that tail or appends when `j == len(d)`.
