"""Minimum spanning tree solver for the make.fun MST Blitz bounty.

Reads one graph from /input/<id>.in and writes the MST total weight (or -1
when the graph is not connected) to /output/<id>.out.

Algorithm: Kruskal with union-find (path halving + union by rank), exact
Python integers throughout (weights go up to 2**62 - 1 and totals can pass
2**63, so no floats anywhere). Loops are skipped, repeated edges are kept
(the lightest copy wins naturally once sorted).
"""

import os


def solve_file(in_path, out_path):
    with open(in_path, "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    n = nums[0]
    # Layout: n, m, then m triples (u, v, w).
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    edges = list(zip(ws, us, vs))
    edges.sort()

    parent = list(range(n))
    rank = [0] * n
    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        if u == v:
            continue
        # find(u) with path halving
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        # find(v) with path halving
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            total += w
            taken += 1
            if taken == need:
                break

    ans = total if taken == need else -1
    with open(out_path, "w") as f:
        f.write(str(ans) + "\n")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    in_path = os.path.join(in_dir, name)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    out_path = os.path.join(out_dir, out_name)
    os.makedirs(out_dir, exist_ok=True)
    solve_file(in_path, out_path)


if __name__ == "__main__":
    main()
