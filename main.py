"""Minimum spanning tree, exact integers, fastest-Kruskal style.

Reads one graph file and writes one integer: the total weight of a
minimum spanning tree, or -1 when the graph is disconnected. The
input/output directories come from the environment when the grader
provides them, and fall back to /input and /output otherwise.
"""
import os


def _locate():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(os.listdir(in_dir))
    src = os.path.join(in_dir, names[0])
    dst = os.path.join(out_dir, names[0][:-3] + ".out")
    return src, dst


def _mst_weight(blob):
    fields = blob.split()
    n = int(fields[0])
    m = int(fields[1])
    if n == 1:
        return 0
    if m == 0:
        return -1
    # Columns of the edge table, as three parallel integer lists.
    tail = fields[2:]
    us = list(map(int, tail[0::3]))
    vs = list(map(int, tail[1::3]))
    ws = list(map(int, tail[2::3]))
    # Order edge indices by weight; sorting plain ints runs in C.
    order = sorted(range(m), key=ws.__getitem__)
    parent = list(range(n))
    rank = [0] * n
    total = 0
    linked = 0
    need = n - 1
    for idx in order:
        a = us[idx]
        b = vs[idx]
        if a == b:
            continue
        # Find with path halving, inlined for both ends.
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]
        if a == b:
            continue
        if rank[a] < rank[b]:
            a, b = b, a
        parent[b] = a
        if rank[a] == rank[b]:
            rank[a] += 1
        total += ws[idx]
        linked += 1
        if linked == need:
            break
    return total if linked == need else -1


def main():
    src, dst = _locate()
    with open(src, "rb") as fh:
        blob = fh.read()
    answer = _mst_weight(blob)
    with open(dst, "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
