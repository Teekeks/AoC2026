from collections import defaultdict

band = ['r', 'o', 'y', 'g', 'b', 'v']


def distance(i1, i2) -> int:
    ic = band.index(i1)
    it = band.index(i2)
    if it < ic:
        it += len(band)
    d = it - ic
    if d <= 0:
        d = len(band)
    return d


def part1(program: str) -> int:
    dist = 0
    current = 'r'
    lookup = {i1: {i2: distance(i1, i2) for i2 in band} for i1 in band}
    for inst in program:
        dist += lookup[current][inst]
        current = inst
    return dist


def part2(program: str) -> int:
    dist = 0
    available = defaultdict(int)
    for inst in program:
        available[inst] += 1
    lookup = {i1: sorted({i2: distance(i1, i2) for i2 in band}.items(), key=lambda x: x[1], reverse=True) for i1 in band}
    current = 'r'
    while sum(available.values()) > 0:
        if available[current] > 0:
            dist += available[current] * len(band)
            available[current] = 0
        else:
            for nv, d in lookup[current]:
                if available[nv] > 0:
                    available[nv] -= 1
                    current = nv
                    dist += d
                    break
    return dist


def process(data):
    data = data[0]
    return part1(data), part2(data)
