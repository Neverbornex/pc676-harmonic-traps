"""PC-676 timing supplement v2. Run against the extracted, cited review archive."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from itertools import combinations
import json
import lzma
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np

TARGET = F("29.74204")
SIX = "01011"


def area(vertices):
    a, b, c = vertices
    return abs((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]))


def partition(index):
    from clock_geometry import triangle
    from clock_cover import SIMPLEX, split
    from clock_witness import T, schedule

    assert len(index) == 1533
    seen = set()
    edges = [[], [], []]

    def visit(path, vertices):
        assert vertices == triangle(path)
        if path not in index:
            assert len(path) < 32
            a, b = split(vertices)
            # The two closed children share the bisecting segment. Verify that
            # their exclusive vertices are the original endpoints and the new
            # common vertex is their midpoint, then verify the area identity.
            common = set(a) & set(b)
            x, = set(a) - common
            y, = set(b) - common
            midpoint = tuple((v+w)/2 for v, w in zip(x, y))
            assert len(common) == 2 and midpoint in common
            assert (common - {midpoint}) | {x, y} == set(vertices)
            assert area(a) > 0 and area(b) > 0 and area(a)+area(b) == area(vertices)
            visit(path+"0", a)
            visit(path+"1", b)
            return
        seen.add(path)
        assert all(min(v) >= 0 and sum(v) == 1 for v in vertices)
        caps = tuple(T*max(v[i] for v in vertices) for i in range(3))
        assert len(index[path]) == len(list(schedule(*caps)))
        for i in range(3):
            coordinates = [v[(i+1)%3] for v in vertices if v[i] == 0]
            if len(coordinates) == 2:
                edges[i].append(tuple(sorted(coordinates)))

    visit("", SIMPLEX)
    assert seen == set(index)
    for intervals in edges:
        end = F(0)
        for left, right in sorted(intervals):
            assert left == end and left < right
            end = right
        assert end == 1
    print("Closed faces s=0, u=0, p=0; interval counts", *(len(e) for e in edges))


def independent_durations():
    from clock_geometry import extents
    from clock_witness import T, PROFILE, schedule

    wait, plateau, cap = F(1,20), F(1,10), F(1,80)
    s, u, p = (T*v for v in extents(SIX))
    assert wait <= s and plateau <= p and cap <= u/6
    assert T-wait-plateau == 4*cap
    # At a vertex of the box sliced by the sum constraint at most one
    # coordinate is strictly between its endpoints (two could be perturbed
    # oppositely). The integer sum in units of cap forces that last one to
    # be an endpoint too. Thus these are all vertices of the closed domain.
    vertices = [tuple(0 if i in zeros else cap for i in range(6))
                for zeros in combinations(range(6), 2)]
    assert len(set(vertices)) == 15
    for durations in vertices:
        assert all(0 <= d <= u/6 for d in durations)
        assert wait+sum(durations)+plateau == T
    zero_rise = list(schedule(F(0), F(0), T))
    assert zero_rise[:6] == [(F(0), a, b) for a,b in zip(PROFILE, PROFILE[1:])]
    assert PROFILE[0] == 0 and PROFILE[-1] == 1
    print("Six individual durations; 15 two-zero vertices, cap", cap, "leaf", SIX)


def decode(root, raw, index):
    count = 0
    with raw.open("wb") as dest:
        for chunk in sorted(root.glob("cdf_*.xz")):
            assert chunk.name == f"cdf_{count:05d}.xz"
            planes = np.frombuffer(lzma.decompress(chunk.read_bytes()), dtype="u1").reshape(-1,8,1450)
            assert 0 < len(planes) <= 2500
            delta = planes.transpose(0,2,1).copy().view("<i8").reshape(-1,10,145)
            dest.write(np.cumsum(delta, axis=0, dtype="<i8").astype("<i8",copy=False).tobytes())
            count += len(planes)
    ids = [i for path in index for i in index[path]]
    assert count == 49708 and len(ids) == 68685
    assert all(type(i) is int for i in ids) and set(ids) == set(range(count))
    return count


def main():
    if not __debug__:
        raise SystemExit("Python assertions must be enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("extracted", type=Path)
    parser.add_argument("--workers", type=int, default=min(os.cpu_count() or 1, 6))
    args = parser.parse_args()
    root = args.extracted.resolve()
    sys.path.insert(0, str(root))
    import clock_review as review
    assert review.ROOT == root
    review.manifest()
    review.algebra()
    index = json.loads((root/"clock_index.json").read_text())
    partition(index)
    independent_durations()
    with TemporaryDirectory() as tmp:
        raw = Path(tmp)/"rows.bin"
        count = decode(root, raw, index)
        with ProcessPoolExecutor(args.workers, initializer=review.worker_init,
                                 initargs=(str(raw),count)) as pool:
            floors = {path: lo for lo,path in pool.map(review.run, sorted(index.items()), chunksize=4)}
    assert set(floors) == set(index)
    for name, path in [("whole timing triangle", min(floors, key=floors.get)),
                       ("six independent durations", SIX)]:
        lo = floors[path]
        assert lo > TARGET
        # Decimal displayed downwards. The comparison above uses a Fraction.
        n = lo*10**10
        k = n.numerator//n.denominator
        print(f"{name}: W >= {k//10**10}.{k%10**10:010d} > {TARGET}; leaf {path}")
    print("Verified 1533 CDF witnesses, 68685 slab uses, all 49708 coefficient slabs.")


if __name__ == "__main__":
    main()
