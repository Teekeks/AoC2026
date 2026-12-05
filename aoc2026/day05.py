from typing import List, Any
from functools import reduce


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
    return int(str(state) + i)


def part1(inp):
    known = {0}
    todo = [(n,) for n in inp]
    while len(todo) > 0:
        t = todo.pop(0)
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
    todo = [(n,) for n in inp]
    while len(todo) > 0:
        t = todo.pop(0)
        ival = reduce(exec_instruction, t, 0)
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
