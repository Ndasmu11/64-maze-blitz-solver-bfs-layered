"""Self-check: sample + every practice maze, via stdin mode."""
import subprocess
import sys

HERE = __file__.rsplit("/", 1)[0]

sample = b"2\n4 5\nS.#..\n..#..\n.#..E\n.....\n3 3\nS#E\n###\n...\n"
want = b"8\n-1\n"
got = subprocess.run([sys.executable, HERE + "/main.py"], input=sample,
                     capture_output=True).stdout
assert got == want, (got, want)

kit = HERE + "/../kit/examples"
for case in ("ex1-brief", "ex2-edges", "p1-practice"):
    with open(f"{kit}/input/{case}.in", "rb") as f:
        data = f.read()
    with open(f"{kit}/reference/{case}.out", "rb") as f:
        want = [l.rsplit(None, 1)[-1] for l in f.read().split(b"\n") if l.strip()]
    got = subprocess.run([sys.executable, HERE + "/main.py"], input=data,
                         capture_output=True).stdout
    got = [l.strip() for l in got.split(b"\n") if l.strip()]
    assert got == want, (case, len(got), len(want))
print("ok")
