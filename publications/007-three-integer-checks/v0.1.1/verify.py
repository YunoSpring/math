"""Three check columns for integer records. Python 3.10+, standard library.
No network access or file modification. Supply the published Note 02 ZIP
as the optional argument to replay the four original measurement vectors.
"""
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile
import json
import sys

NOTE02 = "67d598782093a8156843c3f6e3d6d1c3c4010ebeffa66f5cf814fb0fd4128ad0"


def prime(k):
    return next(p for p in range(k+2, 42) if all(p % j for j in range(2,p)))


def weight(c):
    return sum(map(abs, c)), max(map(abs, c))


@lru_cache(None)
def conic(p):
    """Deterministic integer representatives in a systematic conic basis."""
    def representatives(t):
        for a in range(1, p):
            yield tuple((a*x+p//2) % p-p//2 for x in (1-t, t, t*(t-1)))
    rows = []
    for t in range(2, p):
        col = min(representatives(t), key=lambda c: (*weight(c), c))
        rows.append((*weight(col), t, col))
    return tuple(entry[-1] for entry in sorted(rows))


def matrix(k, scheme="moment"):
    if type(k) is not int or not 1 <= k <= 39:
        raise ValueError("trusted data length must be 1..39")
    if scheme == "moment":
        p = 41 if k <= 20 else 79
        data = [(1, i, (i*i+p//2) % p-p//2) for i in range(1,k+1)]
    elif scheme == "conic":
        data = list(conic(prime(k))[:k])
    else:
        raise ValueError("unrecognized scheme")
    return data + [(-1,0,0), (0,-1,0), (0,0,-1)]


def product(cols, v):
    if len(cols) != len(v) or any(type(x) is not int for x in v):
        raise ValueError("expected an integer vector of the stated length")
    return [sum(x*y for x, y in zip(row, v)) for row in zip(*cols)]


def store(values, scheme="moment"):
    return list(values) + product(matrix(len(values), scheme)[:-3], values)


def inspect(k, received, scheme="moment"):
    """Return a proposal only. No change to received. Positions start at one."""
    cols = matrix(k, scheme)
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


def exercise(data, scheme):
    k = len(data)
    rec = store(data, scheme)
    assert inspect(k, rec, scheme)["state"] == "consistent"
    singles = doubles = 0
    for j in range(k+3):
        for error in [1, -1, 41, -79, 41*79, -(10**80)]:
            obs = rec.copy()
            obs[j] += error
            ans = inspect(k, obs, scheme)
            assert ans["state"] == "one_candidate"
            assert ans["position"] == j+1 and ans["error"] == error
            assert ans["candidate"] == rec and obs == ans["observed"]
            singles += 1
    for i, j in combinations(range(k+3), 2):
        for a, b in [(1, -1), (41, 79), (79, -41), (-41, -79), (10**80, 1)]:
            obs = rec.copy()
            obs[i] += a
            obs[j] += b
            assert inspect(k, obs, scheme)["state"] == "hold"
            doubles += 1
    return singles, doubles


def replay(filename, scheme):
    # No execution or extraction of archive members.
    with open(filename, "rb") as f:
        if sha256(f.read()).hexdigest() != NOTE02:
            raise ValueError("expected the published verification.zip for Note 02 v0.1.1")
        f.seek(0)
        with ZipFile(f) as z:
            cert = json.loads(z.read("certificate.json"))
    data = []
    tables = []
    for name, k, m in [("cubic",2,6), ("repeat",10,21), ("CM",20,42), ("mixed",7,14)]:
        t = cert[name]
        values = [t["readouts"][i] for i in t["indices"]]
        assert len(values) == k and len(t["decoder"]) == m
        assert product(list(zip(*t["decoder"], strict=True)), values) == t["readouts"]
        tables.append(t)
        data += values
        print(name, "checks", store(values, scheme)[-3:], "tests", exercise(values, scheme))
    print("combined", "checks", store(data, scheme)[-3:], "tests", exercise(data, scheme))


    for layout in ("combined", "separate"):
        packets = [data] if layout == "combined" else [data[:2],data[2:12],data[12:32],data[32:]]
        for step in range(max(map(len, packets))+3):
            got = []
            for v in packets:
                word = store(v, scheme)
                word[step % len(word)] += (-1)**step * 41*79
                got.extend(inspect(len(v), word, scheme)["candidate"][:len(v)])
            assert got == data
            for t in tables:
                block = got[:t["rank"]]
                del got[:t["rank"]]
                assert product(list(zip(*t["decoder"], strict=True)), block) == t["readouts"]
            assert not got


def verify():
    if not __debug__:
        raise RuntimeError("run without -O")
    if len(sys.argv) > 2:
        raise ValueError("usage: python -I -B verify.py [verification.zip]")
    for scheme in ("moment","conic"):
        count = 0
        for k in range(1,40):
            p = prime(k) if scheme == "conic" else (41 if k <= 20 else 79)
            for triple in combinations(matrix(k,scheme),3):
                assert determinant(*triple) % p
                count += 1
        assert count == 123409
        totals = [exercise([i*i-4 for i in range(k)],scheme) for k in (2,10,20,7,39)]
        assert list(map(sum,zip(*totals))) == [558,6235]
        for k in (2,7,10,20,39):
            cols = matrix(k,scheme)[:k]
            sums = [sum(map(abs,r)) for r in zip(*cols)]
            peak = max(max(map(abs,c)) for c in cols)
            if k == 39:
                expected = ([163,163,163],11) if scheme=="conic" else ([39,780,780],39)
                assert (sums,peak) == expected
            print(scheme,k,sums,peak)
        # Outside the two-field promise, adding the first column to
        # the three checks can mimic a change of -1 at data position 1.
        false = inspect(2,[0,0,*matrix(2,scheme)[0]],scheme)
        assert false["candidate"] == store([1,0],scheme)
        print("PASS:",scheme,count,"triples, 558 singles, 6235 doubles, triple limit")
        if len(sys.argv) == 2:
            replay(Path(sys.argv[1]),scheme)


if __name__ == "__main__":
    verify()
