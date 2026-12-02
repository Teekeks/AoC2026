from collections import defaultdict


def process(data):
    d = defaultdict(int)
    for i in data:
        d[int(i)] += 1
    s = sorted(d.items(), key=lambda x: x[1], reverse=True)
    r1 = s[0][0] * s[1][0] * s[2][0]
    r2 = s[-1][0] * s[-2][0] * s[-3][0]
    return r1, r2
