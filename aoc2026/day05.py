from typing import List, Any, Tuple
from functools import reduce
from collections import deque


# 0 -> *
# 1 -> /
# 2 -> ->
# 3 -> bksp
# 4 -> oct
# 5 -> A


def transform_input(_input: str) -> List[Tuple]:
    instructions = _input.split('] [')
    instructions[0] = instructions[0][1:]
    instructions[-1] = instructions[-1][:-1]
    res = []
    for i in instructions:
        if i.startswith('*'):
            res.append((0, int(i[1:])))
        elif i.startswith('/'):
            res.append((1, int(i[1:])))
        elif '>' in i:
            res.append((2, *i.split('->')))
        elif i == 'bksp':
            res.append((3,))
        elif i == 'oct':
            res.append((4,))
        else:
            res.append((5, i))
    return res


def exec_instruction(state: int, i: Tuple):
    if i[0] == 0:
        v = state * i[1]
        return state if v > 9999 else v
    if i[0] == 1:
        return int(state / i[1])
    if i[0] == 2:
        return int(str(state).replace(i[1], i[2]))
    if i[0] == 3:
        v = str(state)[:-1]
        return 0 if len(v) == 0 else int(v)
    if i[0] == 4:
        v = int(oct(state)[2:])
        return state if v > 9999 else v
    if state > 999:
        return state
    return int(str(state) + i[1])


def part1(inp):
    known = {0}
    todo = deque([(n,) for n in inp])
    while len(todo) > 0:
        t = todo.popleft()
        ival = reduce(exec_instruction, t, 0)
        if ival in known:
            continue
        known.add(ival)
        if len(t) == 3:
            continue
        todo.extend((*t, a) for a in inp)
    return sum(known)


def part2(inp):
    known = {0}
    todo = deque([(n,) for n in inp])
    while len(todo) > 0:
        t = todo.popleft()
        ival = reduce(exec_instruction, t, 0)
        if ival in known:
            continue
        known.add(ival)
        todo.extend((*t, a) for a in inp)
    return sum(known)


def process(data: List[str]) -> (Any, Any):
    instructions = transform_input(data[0])
    return part1(instructions), part2(instructions)
