"""64-Maze Blitz: fastest exact shortest-path solver for grid mazes.

Reads one batch from /input/<id>.in, writes one answer per maze to
/output/<id>.out. Python 3.13, standard library only, no network.

Algorithm: bidirectional breadth-first search, layer by layer, over a
flat grid padded with a one-cell wall border. The side whose current
layer is smaller expands next (ties: the smaller frontier), so the two
search depths stay within one of each other; within one layer expansion
the smallest meeting total is returned, which is the shortest path
(subpaths of a shortest path are shortest, so the first layer in which
the frontiers can meet already contains a vertex of a shortest path).
Versus a one-sided BFS this visits roughly half the cells on long
corridors and open grids, and with the smaller-frontier-first rule a
maze whose start (or exit) sits in a small walled pocket costs about
the pocket plus a few layers of the open side, not the whole open side.
"""

import os

WALL = 35  # ord('#')


def bfs(grid, start, goal, w2, n):
    """Shortest 4-directional path length from start to goal, or -1.

    grid: bytearray, '#' is a wall, anything else is open. The grid is
    padded with walls, so all four neighbours of any cell are valid
    indices. side: 0 = unvisited, 1 = reached from start, 2 = from goal.
    dist: distance from the side that first reached the cell.
    """
    side = bytearray(n)
    dist = [0] * n
    side[start] = 1
    side[goal] = 2
    f1 = [start]
    f2 = [goal]
    d1 = 0
    d2 = 0
    g = grid
    sd = side
    dt = dist
    while f1 and f2:
        if d1 < d2 or (d1 == d2 and len(f1) <= len(f2)):
            cur = f1
            dcur = d1
            mine = 1
            other = 2
        else:
            cur = f2
            dcur = d2
            mine = 2
            other = 1
        nd = dcur + 1
        nxt = []
        append = nxt.append
        best = -1
        for u in cur:
            v = u - 1
            if g[v] != WALL:
                sv = sd[v]
                if sv == 0:
                    sd[v] = mine
                    dt[v] = nd
                    append(v)
                elif sv == other:
                    tot = nd + dt[v]
                    if best < 0 or tot < best:
                        best = tot
            v = u + 1
            if g[v] != WALL:
                sv = sd[v]
                if sv == 0:
                    sd[v] = mine
                    dt[v] = nd
                    append(v)
                elif sv == other:
                    tot = nd + dt[v]
                    if best < 0 or tot < best:
                        best = tot
            v = u - w2
            if g[v] != WALL:
                sv = sd[v]
                if sv == 0:
                    sd[v] = mine
                    dt[v] = nd
                    append(v)
                elif sv == other:
                    tot = nd + dt[v]
                    if best < 0 or tot < best:
                        best = tot
            v = u + w2
            if g[v] != WALL:
                sv = sd[v]
                if sv == 0:
                    sd[v] = mine
                    dt[v] = nd
                    append(v)
                elif sv == other:
                    tot = nd + dt[v]
                    if best < 0 or tot < best:
                        best = tot
        if best >= 0:
            return best
        if not nxt:
            return -1
        if mine == 1:
            f1 = nxt
            d1 = nd
        else:
            f2 = nxt
            d2 = nd
    return -1


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    in_name = names[0]
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    t = int(lines[0])
    p = 1
    out = []
    for _ in range(t):
        header = lines[p]
        p += 1
        sp = header.find(b" ")
        rows_n = int(header[:sp])
        cols_n = int(header[sp + 1:])
        rows = lines[p:p + rows_n]
        p += rows_n
        w2 = cols_n + 2
        n = (rows_n + 2) * w2
        grid = bytearray(b"#" * n)
        start = -1
        goal = -1
        for ri in range(rows_n):
            row = rows[ri]
            if len(row) != cols_n:
                row = row[:cols_n]
            o = (ri + 1) * w2 + 1
            grid[o:o + cols_n] = row
            j = row.find(b"S")
            if j >= 0:
                start = o + j
            j = row.find(b"E")
            if j >= 0:
                goal = o + j
        if start < 0 or goal < 0:
            out.append("-1")
        else:
            out.append(str(bfs(grid, start, goal, w2, n)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = os.path.splitext(in_name)[0] + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
