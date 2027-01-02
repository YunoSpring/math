"""Three check columns for integer records. Python 3.10+, standard library.
No network access or file modification. Supply the published Note 02 ZIP
as the optional argument to replay the four original measurement vectors.
"""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile
import json
import sys

NOTE02 = "67d598782093a8156843c3f6e3d6d1c3c4010ebeffa66f5cf814fb0fd4128ad0"


def matrix(k):
    if type(k) is not int or not 1 <= k <= 39:
        raise ValueError("trusted data length must be 1..39")
    p = 41 if k <= 20 else 79
    data = [(1, i, (i*i+p//2) % p-p//2) for i in range(1, k+1)]
    return data + [(-1, 0, 0), (0, -1, 0), (0, 0, -1)]


def product(cols, v):
    if len(cols) != len(v) or any(type(x) is not int for x in v):
        raise ValueError("expected an integer vector of the stated length")
    return [sum(x*y for x, y in zip(row, v)) for row in zip(*cols)]


def store(values):
    return list(values) + product(matrix(len(values))[:-3], values)


def inspect(k, received):
    """Return a proposal only. No change to received. Positions start at one."""
    cols = matrix(k)
    s = product(cols, received)
    result = dict(observed=list(received), syndrome=s)
    if not any(s):
        return dict(result, state="consistent")
    for j, col in enumerate(cols):
        t = next(i for i, x in enumerate(col) if x)
        amount, rem = divmod(s[t], col[t])
        if rem or any(amount*x != y for x, y in zip(col, s)):
            continue
        candidate = list(received)
        candidate[j] -= amount
        if any(product(cols, candidate)):
            raise ArithmeticError("candidate check failed")
        return dict(result, state="one_candidate", position=j+1,
                    error=amount, candidate=candidate)
    return dict(result, state="hold")


def determinant(u, v, w):
    a, b, c = u
    d, e, f = v
    g, h, i = w
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)


def exercise(data):
    k = len(data)
    rec = store(data)
    assert inspect(k, rec)["state"] == "consistent"
    singles = doubles = 0
    for j in range(k+3):
        for error in [1, -1, 41, -79, 41*79, -(10**80)]:
            obs = rec.copy()
            obs[j] += error
            ans = inspect(k, obs)
            assert ans["state"] == "one_candidate"
            assert ans["position"] == j+1 and ans["error"] == error
            assert ans["candidate"] == rec and obs == ans["observed"]
            singles += 1
    for i, j in combinations(range(k+3), 2):
        for a, b in [(1, -1), (41, 79), (79, -41), (-41, -79), (10**80, 1)]:
            obs = rec.copy()
            obs[i] += a
            obs[j] += b
            assert inspect(k, obs)["state"] == "hold"
            doubles += 1
    return singles, doubles


def replay(filename):
    # No execution or extraction of archive members.
    with open(filename, "rb") as f:
        if sha256(f.read()).hexdigest() != NOTE02:
            raise ValueError("expected the published verification.zip for Note 02 v0.1.1")
        f.seek(0)
        with ZipFile(f) as z:
            cert = json.loads(z.read("certificate.json"))
    data = []
    for name, k, m in [("cubic",2,6), ("repeat",10,21), ("CM",20,42), ("mixed",7,14)]:
        t = cert[name]
        values = [t["readouts"][i] for i in t["indices"]]
        assert len(values) == k and len(t["decoder"]) == m
        assert product(list(zip(*t["decoder"], strict=True)), values) == t["readouts"]
        data += values
        print(name, "checks", store(values)[-3:], "tests", exercise(values))
    print("combined", "checks", store(data)[-3:], "tests", exercise(data))


def verify():
    if not __debug__:
        raise RuntimeError("run without -O")
    count = 0
    for k in range(1, 40):
        p = 41 if k <= 20 else 79
        for triple in combinations(matrix(k), 3):
            assert determinant(*triple) % p
            count += 1
    assert count == 123409
    assert [sum(abs(v[2]) for v in matrix(k)[:k]) for k in (20,39)] == [186,780]
    totals = [exercise([i*i-4 for i in range(k)]) for k in (2,10,20,7,39)]
    assert list(map(sum, zip(*totals))) == [558,6235]
    # Beyond the promise: changing all three checks can mimic a data error.
    false = inspect(2, [0,0,1,1,1])
    assert false["candidate"] == store([1,0])
    print("PASS:", count, "triples, 558 single and 6235 double injections, triple-error limit")
    if len(sys.argv) == 2:
        replay(Path(sys.argv[1]))
    elif len(sys.argv) != 1:
        raise ValueError("usage: python -I -B verify.py [verification.zip]")


if __name__ == "__main__":
    verify()
