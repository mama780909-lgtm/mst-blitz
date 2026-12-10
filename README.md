# Minimum Spanning Tree Blitz

Fast exact MST solver (Kruskal + union-find, pure Python 3.13 standard
library) for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins"
bounty.

`main.py` reads one graph from `/input/<id>.in` (first line `n m`, then `m`
lines `u v w`) and writes the total weight of a minimum spanning tree — or
`-1` when the graph is not connected — to `/output/<id>.out`.
