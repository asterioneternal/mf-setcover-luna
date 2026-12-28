# mf-setcover-luna

Exact minimum set cover solver in pure Python 3.13 (make.fun bounty).

Reads the batch from the grader input file, writes one integer per instance
(minimum number of subsets, or -1 when the universe cannot be covered).

Method: subset domination reduction, forced-set propagation, greedy upper
bound, then iterative-deepening DFS for covers of size lb, lb+1, ... with
memoized fail/ok states.
