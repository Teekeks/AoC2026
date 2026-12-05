from typing import List, Any
from itertools import product


def exec_instruction(state: int, i: str):
    if i.startswith('*'):
        v = state * int(i[1:])
        return state if v > 9999 else v
    if i.startswith('/'):
        return int(state / int(i[1:]))
    if '>' in i:
        return int(str(state).replace(*i.split('->')))
    if i == 'bksp':
        v = str(state)[:-1]
        return 0 if len(v) == 0 else int(v)
    if i == 'oct':
        v = int(oct(state)[2:])
        return state if v > 9999 else v
    if state > 999:
        return state
    return int(str(state) + i) if state != 0 else int(i)


def exec_instructions(i) -> int:
    v = 0
    for _i in i:
        v = exec_instruction(v, _i)
    return v


def part1(inp):
    combs = list(product(inp, repeat=3)) + list(product(inp, repeat=2)) + [(n,) for n in inp]
    results = set()
    for c in combs:
        results.add(exec_instructions(c))
    return sum(results)


def part2(inp):
    known = {0}
    todo = [(n,) for n in inp]
    while len(todo) > 0:
        t = todo.pop(0)
        ival = exec_instructions(t)
        if ival in known:
            continue
        known.add(ival)
        todo.extend((*t, a) for a in inp)
    return sum(known)


def process(data: List[str]) -> (Any, Any):
    instructions = data[0].split('] [')
    instructions[0] = instructions[0][1:]
    instructions[-1] = instructions[-1][:-1]
    return part1(instructions), part2(instructions)
