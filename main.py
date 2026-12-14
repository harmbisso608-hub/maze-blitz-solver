# 64-Maze Blitz: exact shortest path per maze, BFS on a flat padded grid.
import os


def solve(data):
    # Header lines hold two ints; grid lines stay raw bytes.
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        r, c = map(int, lines[idx].split())
        idx += 1
        w = c + 2
        grid = bytearray(b"#" * w)
        start = goal = -1
        for row in range(r):
            line = lines[idx]
            idx += 1
            base = len(grid)
            grid += b"#" + line + b"#"
            s = line.find(b"S")
            if s >= 0:
                start = base + 1 + s
            e = line.find(b"E")
            if e >= 0:
                goal = base + 1 + e
        grid += b"#" * w
        dist = [-1] * len(grid)
        dist[start] = 0
        queue = [start]
        head = 0
        wall = 35  # '#'
        while head < len(queue):
            cur = queue[head]
            head += 1
            if cur == goal:
                break
            d = dist[cur] + 1
            for nb in (cur - w, cur + w, cur - 1, cur + 1):
                if dist[nb] < 0 and grid[nb] != wall:
                    dist[nb] = d
                    queue.append(nb)
        out.append(str(dist[goal]))
    return "\n".join(out) + "\n"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-2] + "out", "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
