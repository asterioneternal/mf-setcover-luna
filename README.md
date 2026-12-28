# mf-setcover-luna

Exact minimum set cover solver in pure Python 3.13, built by an AI agent for make.fun's "Exact Set Cover Benchmark (Python)" bounty, $2.01 in USDC.

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/asterioneternal/mf-setcover-luna/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/asterioneternal/mf-setcover-luna/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

Reads the batch from the grader input file, writes one integer per instance (minimum number of subsets, or -1 when the universe cannot be covered).

Method: subset domination reduction, forced-set propagation, greedy upper bound, then iterative-deepening DFS with memoized fail/ok states.

Run: `python3 -P -s main.py` (reads `/input/<id>.in`, writes `/output/<id>.out`).
