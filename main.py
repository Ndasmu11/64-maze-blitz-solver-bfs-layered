"""64-Maze Blitz: shortest path S -> E in each maze, batched.

Reads /input/<id>.in, writes /output/<id>.out (stdin/stdout fallback keeps
the listing's sample check working).
"""
import os
import sys

# '#' is a wall (1); every other byte is open (0).
WALL = bytes(1 if i == 35 else 0 for i in range(256))


def bfs(g, rows, cols):
    w = cols + 2
    vis = bytearray(b"\x01") * ((rows + 2) * w)  # border + walls = 1
    for r in range(rows):
        b = (r + 1) * w + 1
        vis[b:b + cols] = g[r * cols:(r + 1) * cols].translate(WALL)

    p = g.find(b"S")
    s = (p // cols + 1) * w + p % cols + 1
    p = g.find(b"E")
    e = (p // cols + 1) * w + p % cols + 1
    if s == e:
        return 0

    vis[s] = 1
    front = [s]
    d = 0
    while front:
        d += 1
        nxt = []
        ap = nxt.append  # bound once per layer, not once per cell
        for p in front:
            for nb in (p - 1, p + 1, p - w, p + w):
                if not vis[nb]:
                    if nb == e:
                        return d
                    vis[nb] = 1
                    ap(nb)
        front = nxt
    return -1


def solve(data):
    tok = data.split()
    t = int(tok[0])
    i = 1
    out = []
    for _ in range(t):
        r = int(tok[i])
        c = int(tok[i + 1])
        i += 2
        out.append(str(bfs(b"".join(tok[i:i + r]), r, c)))
        i += r
    return ("\n".join(out) + "\n").encode()


def main():
    data = sys.stdin.buffer.read()
    if data:
        sys.stdout.buffer.write(solve(data))
        return
    name = sorted(n for n in os.listdir("/input") if n.endswith(".in"))[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", name[:-3] + ".out"), "wb") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
