from collections import deque
from pprint import pprint
from typing import List, Any

# 1 -> [relative] to [key]
# 2 -> [between_1] [between_2]


def part1(data: List[str]) -> Any:
    definitions = {}
    known = {}
    for line in data:
        key, _, *d = line.split(' ')
        if d[0] == 'at':
            known[key] = complex(*map(int, d[1].split(',')))
        else:
            if len(d) == 3:
                definitions[key] = (1, complex(*map(int, d[0].split(','))), d[2])
            else:
                definitions[key] = (2, d[1], d[3])
    # pprint(known)
    # pprint(definitions)
    while 'SHOVEL' not in known:
        queue = deque(['SHOVEL'])
        while queue:
            item = queue.popleft()
            if item in known:
                continue
            de = definitions[item]
            if de[0] == 1:
                if de[2] not in known:
                    queue.append(de[2])
                    continue
                known[item] = de[1] + known[de[2]]
            else:
                if de[1] not in known:
                    queue.append(de[1])
                if de[2] not in known:
                    queue.append(de[2])
                if de[1] in known and de[2] in known:
                    known[item] = (known[de[1]] + known[de[2]]) / 2
    res = known['SHOVEL']
    return f'{int(res.real)},{int(res.imag)}'


def part2(data: List[str]) -> Any:
    return 0


def process(data: List[str]) -> (Any, Any):
    # pprint(data)
    return part1(data), part2(data)
