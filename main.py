import os
import sys


def solve(data):
    tok = data.split()
    if not tok:
        return b""
    t = int(tok[0])
    out = []
    append = out.append
    i = 1
    for _ in range(t):
        r = int(tok[i])
        c = int(tok[i + 1])
        i += 2
        w = c + 2
        grid = bytearray(b"#" * (w * (r + 2)))
        start = -1
        target = -1
        for row in range(r):
            line = tok[i]
            i += 1
            base = (row + 1) * w + 1
            grid[base:base + c] = line
            if start < 0:
                p = line.find(83)  # 'S'
                if p >= 0:
                    start = base + p
            if target < 0:
                p = line.find(69)  # 'E'
                if p >= 0:
                    target = base + p
        # Breadth-first search, layer by layer, over the padded flat grid.
        # Visited cells are turned into walls in place.
        grid[start] = 35
        g = grid  # local binding: the inner loop indexes the grid constantly
        frontier = [start]
        dist = 0
        ans = -1
        while frontier:
            dist += 1
            nxt = []
            add = nxt.append
            for node in frontier:
                n = node - 1
                if g[n] != 35:
                    if n == target:
                        ans = dist
                        frontier = None
                        break
                    g[n] = 35
                    add(n)
                n = node + 1
                if g[n] != 35:
                    if n == target:
                        ans = dist
                        frontier = None
                        break
                    g[n] = 35
                    add(n)
                n = node - w
                if g[n] != 35:
                    if n == target:
                        ans = dist
                        frontier = None
                        break
                    g[n] = 35
                    add(n)
                n = node + w
                if g[n] != 35:
                    if n == target:
                        ans = dist
                        frontier = None
                        break
                    g[n] = 35
                    add(n)
            else:
                frontier = nxt
                continue
            break
        append(str(ans))
    return ("\n".join(out) + "\n").encode()


def main():
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
