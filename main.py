import os
import sys


def solve_instance(u, subsets):
    full = (1 << u) - 1
    union = 0
    for s in subsets:
        union |= s
    if union != full:
        return -1
    if full in subsets:
        return 1

    # keep only maximal, unique, non-empty subsets
    uniq = sorted({s for s in subsets if s}, key=lambda x: -x.bit_count())
    sets = []
    for s in uniq:
        dominated = False
        for t in sets:
            if s & ~t == 0:
                dominated = True
                break
        if not dominated:
            sets.append(s)
    sets = [s & full for s in sets if s != full]
    if not sets:
        return 1

    # forced sets: an element covered by only one remaining set forces that set
    unc = full
    n_forced = 0
    cur = sets
    while True:
        new_sets = []
        for s in cur:
            s2 = s & unc
            if s2:
                new_sets.append(s2)
        cur = new_sets
        counts = {}
        for s in cur:
            m = s
            while m:
                b = m & -m
                counts[b] = counts.get(b, 0) + 1
                m ^= b
        if not counts:
            return -1
        forced_bit = None
        for b, c in counts.items():
            if c == 1:
                forced_bit = b
                break
        if forced_bit is None:
            break
        for s in cur:
            if s & forced_bit:
                unc &= ~s
                n_forced += 1
                break
        if unc == 0:
            return n_forced

    # reduce sets to uncovered elements, drop empties, dedupe, keep maximal
    red = sorted({s & unc for s in cur if s & unc}, key=lambda x: -x.bit_count())
    keep = []
    for s in red:
        if not any(s & ~t == 0 for t in keep):
            keep.append(s)
    sets = keep
    n = len(sets)
    if n == 0:
        return -1
    if unc in sets:
        return n_forced + 1

    # element (bit) -> tuple of set indices
    elem_lists = {}
    for i, s in enumerate(sets):
        m = s
        while m:
            b = m & -m
            elem_lists.setdefault(b, []).append(i)
            m ^= b
    for b in elem_lists:
        elem_lists[b] = tuple(elem_lists[b])

    # greedy upper bound
    g = 0
    rem = unc
    while rem:
        best = 0
        best_i = -1
        for i in range(n):
            c = (sets[i] & rem).bit_count()
            if c > best:
                best = c
                best_i = i
        rem &= ~sets[best_i]
        g += 1

    sys.setrecursionlimit(100000)
    fail_memo = {}
    ok_memo = {}
    node_cache = {}

    # strong lower bound: greedy packing of elements pairwise not sharing a set
    def lower_bound(rem):
        lb = 0
        m = rem
        while m:
            best_b = 0
            best_len = 1 << 30
            best_blk = 0
            mm = m
            while mm:
                b = mm & -mm
                lst = elem_lists[b]
                if len(lst) < best_len:
                    blk = 0
                    for i in lst:
                        blk |= sets[i]
                    best_len = len(lst)
                    best_b = b
                    best_blk = blk
                    if best_len <= 1:
                        break
                mm ^= b
            lb += 1
            m &= ~best_blk
        return lb

    def node_info(rem):
        info = node_cache.get(rem)
        if info is not None:
            return info
        pc = rem.bit_count()
        mx = 0
        for i in range(n):
            c = (sets[i] & rem).bit_count()
            if c > mx:
                mx = c
        # pick uncovered element with fewest candidate sets
        best_b = 0
        best_len = 1000
        m = rem
        while m:
            b = m & -m
            l = len(elem_lists[b])
            if l < best_len:
                best_len = l
                best_b = b
                if l <= 1:
                    break
            m ^= b
        covs = []
        for i in elem_lists[best_b]:
            c = sets[i] & rem
            skip = False
            for c2 in covs:
                if c & ~c2 == 0:
                    skip = True
                    break
            if not skip:
                covs.append(c)
        covs.sort(key=lambda c: -c.bit_count())
        info = (pc, mx, covs)
        node_cache[rem] = info
        return info

    lb_cache = {}

    def lb_of(rem):
        lb = lb_cache.get(rem)
        if lb is None:
            lb = lower_bound(rem)
            lb_cache[rem] = lb
        return lb

    def dfs(rem, k):
        if rem == 0:
            return True
        if k == 0:
            return False
        f = fail_memo.get(rem)
        if f is not None and f >= k:
            return False
        o = ok_memo.get(rem)
        if o is not None and o <= k:
            return True
        pc, mx, covs = node_info(rem)
        if mx == 0:
            fail_memo[rem] = k if f is None else max(f, k)
            return False
        if -(-pc // mx) > k:
            fail_memo[rem] = k if f is None else max(f, k)
            return False
        if pc == mx and covs and covs[0].bit_count() == pc:
            ok_memo[rem] = 1 if o is None else min(o, 1)
            return True
        for c in covs:
            r2 = rem & ~c
            if r2 and -(-(r2.bit_count()) // mx) > k - 1:
                continue
            if dfs(r2, k - 1):
                ok_memo[rem] = k if o is None else min(o, k)
                return True
        fail_memo[rem] = k if f is None else max(f, k)
        return False

    lb0 = lower_bound(unc)

    opt = None
    for k in range(g, max(lb0, 1) - 1, -1):
        if dfs(unc, k):
            opt = k
    if opt is None:
        return -1
    return n_forced + opt


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(outdir):
        os.makedirs(outdir, exist_ok=True)
    names = [f for f in os.listdir(indir) if f.endswith(".in")]
    if not names:
        names = os.listdir(indir)
    name = names[0]
    with open(os.path.join(indir, name), "r") as f:
        data = f.read().split("\n")
    idx = 0
    t = int(data[idx])
    idx += 1
    out = []
    for _ in range(t):
        um = data[idx].split()
        idx += 1
        u = int(um[0])
        m = int(um[1])
        subsets = []
        for _ in range(m):
            parts = data[idx].split()
            idx += 1
            mask = 0
            for x in parts[1:]:
                mask |= 1 << int(x)
            subsets.append(mask)
        out.append(str(solve_instance(u, subsets)))
    outname = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(outdir, outname), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
