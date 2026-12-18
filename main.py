import os
from os import listdir, path

# Fastest maze shortest-path solver.
#
# Each maze stays as raw bytes with its newlines in place: the newline at
# the end of a row is a wall, so with one extra wall row padded above and
# below, every neighbour of every cell is simply +-1 or +-stride and no
# bounds checks are needed. The search is a breadth-first expansion one
# whole level at a time from S: the frontier is a plain list, visited
# cells are stamped as walls in the grid itself, and no distance array is
# kept -- the level counter is the distance. That measured faster than a
# bidirectional search on every synthetic shape tried (open, sparse,
# random walls, perfect mazes, serpentines, no-path), because the second
# frontier's bookkeeping cost more than the cells it saved. A maze with
# no walls at all is answered directly with the Manhattan distance.


def solve(maze):
    nl = maze.find(b"\n")
    width = len(maze) if nl < 0 else nl
    stride = width + 1
    s = maze.find(b"S")
    if not maze.count(35):  # no '#': open grid
        e = maze.find(b"E")
        sr, sc = divmod(s, stride)
        er, ec = divmod(e, stride)
        return abs(sr - er) + abs(sc - ec)
    grid = bytearray(b"#" * stride + maze + b"\n" + b"#" * stride)
    s += stride
    grid[s] = 35
    frontier = [s]
    depth = 0
    g = grid
    st = stride
    while frontier:
        depth += 1
        nxt = []
        append = nxt.append
        for cell in frontier:
            n = cell - 1
            v = g[n]
            if v == 46:  # '.'
                g[n] = 35
                append(n)
            elif v == 69:  # 'E'
                return depth
            n = cell + 1
            v = g[n]
            if v == 46:
                g[n] = 35
                append(n)
            elif v == 69:
                return depth
            n = cell - st
            v = g[n]
            if v == 46:
                g[n] = 35
                append(n)
            elif v == 69:
                return depth
            n = cell + st
            v = g[n]
            if v == 46:
                g[n] = 35
                append(n)
            elif v == 69:
                return depth
        frontier = nxt
    return -1


def run(data):
    if not data:
        return ""
    return "\n".join(str(solve(m)) for m in data.rstrip(b"\n").split(b"\n\n")) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if path.isdir(in_dir):
        names = [f for f in listdir(in_dir) if f.endswith(".in")]
    if names:
        for name in names:
            with open(path.join(in_dir, name), "rb") as fh:
                result = run(fh.read())
            os.makedirs(out_dir, exist_ok=True)
            with open(path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(result)
    else:
        import sys

        sys.stdout.write(run(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
