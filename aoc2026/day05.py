from pprint import pprint
from typing import List, Any
from itertools import product


test_data = ['[9] [*9] [/2] [1->9] [oct] [bksp]']


def exec_instruction(state: str, i: str):
    if i.startswith('*'):
        return str(int(state) * int(i[1:]))
    if i.startswith('/'):
        return str(int(int(state) / int(i[1:])))
    if '>' in i:
        return state.replace(*i.split('->'))
    if i == 'bksp':
        v = state[:-1]
        return '0' if len(v) == 0 else v
    if i == 'oct':
        return oct(int(state))[2:]
    return state + i if state != '0' else i


def exec_instructions(i) -> str:
    v = '0'
    for _i in i:
        v = exec_instruction(v, _i)
    return v


def part1(inp):
    combs = list(product(inp, repeat=3)) + list(product(inp, repeat=2)) + [(n,) for n in inp]
    results = set()
    for c in combs:
        results.add(int(exec_instructions(c)))
    return sum(results)


def process(data: List[str]) -> (Any, Any):
    instructions = data[0].split('] [')
    instructions[0] = instructions[0][1:]
    instructions[-1] = instructions[-1][:-1]
    r1, r2 = part1(instructions), 0
    # pprint(data)
    return r1, r2
