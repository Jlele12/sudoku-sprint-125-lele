#!/usr/bin/env python3
"""Batch 9x9 Sudoku solver: bitmask constraint propagation (naked + hidden singles)
with MRV backtracking. Pure standard library."""
import sys

FULL = 0x3FE
POP = [bin(i).count("1") for i in range(1024)]
BOX = [(i // 27) * 3 + (i % 9) // 3 for i in range(81)]

def _build():
    units_of, pos_of, peers = [], [], []
    for i in range(81):
        r, c, b = i // 9, i % 9, BOX[i]
        units_of.append((r, 9 + c, 18 + b))
        pos_of.append((c, r, (r % 3) * 3 + (c % 3)))
        peers.append(tuple(j for j in range(81) if j != i and
                           (j // 9 == r or j % 9 == c or BOX[j] == b)))
    cell_of = []
    for u in range(9):
        cell_of.append(tuple(u * 9 + p for p in range(9)))
    for u in range(9, 18):
        c = u - 9
        cell_of.append(tuple(p * 9 + c for p in range(9)))
    for u in range(18, 27):
        b = u - 18
        cell_of.append(tuple(((b // 3) * 3 + p // 3) * 9 + (b % 3) * 3 + p % 3
                             for p in range(9)))
    return tuple(units_of), tuple(pos_of), tuple(peers), tuple(cell_of)

UNITS_OF, POS_OF, PEERS, CELL_OF = _build()
KIND = (0,) * 9 + (1,) * 9 + (2,) * 9  # unit id -> index into POS_OF[cell]

def _valid(sol):
    want = 0x3FE
    for u in range(9):
        m = 0
        for c in range(9):
            m |= 1 << sol[u * 9 + c]
        if m != want:
            return False
        m = 0
        for r in range(9):
            m |= 1 << sol[r * 9 + u]
        if m != want:
            return False
    for b in range(9):
        m = 0
        r0 = (b // 3) * 3
        c0 = (b % 3) * 3
        for dr in range(3):
            base = (r0 + dr) * 9 + c0
            m |= (1 << sol[base]) | (1 << sol[base + 1]) | (1 << sol[base + 2])
        if m != want:
            return False
    return True

def solve(g):
    cand = [FULL] * 81
    vals = [0] * 81
    ud = [0x1FF] * 243  # ud[u*9+d-1]: 9-bit mask of positions in unit u where digit d fits
    queue = []          # pending (cell, digit) assignment events

    units_of = UNITS_OF
    pos_of = POS_OF
    peers = PEERS
    cell_of = CELL_OF
    kind = KIND

    def elim(j, d):
        """Remove digit d from cell j's candidates. Returns False on contradiction."""
        b2 = 1 << d
        cj = cand[j]
        if not (cj & b2):
            return True
        for u in units_of[j]:
            idx = u * 9 + d - 1
            m = ud[idx]
            if m:
                m &= ~(1 << pos_of[j][kind[u]])
                if not m:
                    return False
                ud[idx] = m
                if not (m & (m - 1)):
                    queue.append((cell_of[u][m.bit_length() - 1], d))
        cj &= ~b2
        cand[j] = cj
        if not cj:
            return False
        if not (cj & (cj - 1)):
            queue.append((j, cj.bit_length() - 1))
        return True

    def run_queue():
        while queue:
            i, v = queue.pop()
            if vals[i]:
                if vals[i] != v:
                    return False
                continue
            bit = 1 << v
            if not (cand[i] & bit):
                return False
            # drop every other candidate digit of i first
            others = cand[i] & ~bit
            while others:
                d = others.bit_length() - 1
                others &= ~(1 << d)
                if not elim(i, d):
                    return False
                if not (cand[i] & bit):
                    return False
            cand[i] = 0
            vals[i] = v
            for u in units_of[i]:
                ud[u * 9 + v - 1] = 0
            for j in peers[i]:
                if cand[j] & bit:
                    if not elim(j, v):
                        return False
        return True

    for i in range(81):
        v = g[i]
        if v:
            queue.append((i, v))
    if not run_queue():
        return None

    def rec():
        best = -1; bm = 0; bn = 10
        for i in range(81):
            m = cand[i]
            if m:
                n = POP[m]
                if n < bn:
                    bn = n; best = i; bm = m
                    if n == 2:
                        break
        if best < 0:
            return _valid(vals)
        sc = cand[:]; sv = vals[:]; su = ud[:]; sq = queue[:]
        m = bm
        while m:
            bit = m & -m
            m ^= bit
            v = bit.bit_length() - 1
            queue.append((best, v))
            if run_queue() and rec():
                return True
            cand[:] = sc; vals[:] = sv; ud[:] = su; queue[:] = sq
        return False

    if rec():
        return vals
    return None

def main():
    argv = sys.argv
    if len(argv) > 2:
        inp, outp = argv[1], argv[2]
    else:
        import os
        files = sorted(os.listdir("/input"))
        name = files[0]
        stem = name[:-3] if name.endswith(".in") else name
        inp = "/input/" + name
        outp = "/output/" + stem + ".out"
    with open(inp, "rb") as f:
        data = f.read().decode()
    lines = data.split("\n")
    n = int(lines[0].strip())
    out = []
    solve_fn = solve
    for k in range(1, n + 1):
        line = lines[k]
        g = [ord(ch) - 48 for ch in line if "1" <= ch <= "9" or ch == "0"]
        out.append("".join(map(str, solve_fn(g))))
    with open(outp, "wb") as f:
        f.write(("\n".join(out) + "\n").encode())

if __name__ == "__main__":
    main()
