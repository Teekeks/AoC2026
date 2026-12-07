from pprint import pprint
from typing import List, Any
from collections import defaultdict


def get_matrix(v12: complex, v13: complex, u12: complex, u13: complex) -> tuple[complex, complex]:
    # vij = expecetd vectro from id i to j, uij calculated vector from i to j.
    d = u12.real * u13.imag - u13.real * u12.imag
    r1_real = (u13.imag * v12.real - u12.imag * v13.real) / d
    r1_imag = (u13.imag * v12.imag - u12.imag * v13.imag) / d
    r2_real = (u12.real * v13.real - u13.real * v12.real) / d
    r2_imag = (u12.real * v13.imag - u13.real * v12.imag) / d
    return complex(r1_real, r1_imag), complex(r2_real, r2_imag)


def process(data: List[str]) -> (Any, Any):
    connections = defaultdict(set)
    for line in data:
        pr, sec = line.split('-')
        parts = sec.split(',')
        connections[pr] = set(parts)
    for k in list(connections):
        for v in connections[k]:
            connections[v].add(k)
    # find one edge by having only 2 connections
    e1 = list(filter(lambda k: len(connections[k]) == 2, connections.keys()))[0]
    nid_x, nid_y = connections[e1]
    x = 0 + 1j
    y = 1 + 0j
    pos_lookup = {0j: e1, 1j: nid_x, 1 + 0j: nid_y}
    pos_reverse = {e1: 0j, nid_x: 1j, nid_y: 1 + 0j}
    # find all corner pieces by linking through the connected pieces that have c3 till they reach a c2 piece
    while len(connections[nid_x]) == 3:
        for e in connections[nid_x]:
            if len(connections[e]) < 4 and e not in pos_reverse.keys():
                nid_x = e
                x += 1j
                pos_lookup[x] = e
                pos_reverse[e] = x
                break
    while len(connections[nid_y]) == 3:
        for e in connections[nid_y]:
            if len(connections[e]) < 4 and e not in pos_reverse.keys():
                nid_y = e
                y += 1
                pos_lookup[y] = e
                pos_reverse[e] = y
                break
    width = x.imag
    mid = complex(width / 2, width / 2)
    # fill half the grid from top left to mid mid using top and left of pos to find common link not in grid yet
    for sx in range(1, int(width)):
        for sy in range(1, int(width)):
            sp = complex(sx, sy)
            for can in connections[pos_lookup[sp - 1j]]:
                if can in connections[pos_lookup[sp - 1]] and can not in pos_reverse:
                    pos_lookup[sp] = can
                    pos_reverse[can] = sp
                    break
    # for sx in range(int(width)):
    #     s = ''
    #     for sy in range(int(width)):
    #         sp = complex(sx, sy)
    #         if sp in pos_lookup:
    #             s += str(len(connections[pos_lookup[sp]])) + '|'
    #     print(s[:-1])
    z = pos_reverse['2026']
    p1 = pos_reverse['1']
    u12, u13 = pos_reverse['2'] - p1, pos_reverse['3'] - p1
    v1, v2, v3 = 47+30j, 29+59j, 56+35j
    v12, v13 = v2 - v1, v3 - v1
    m1, m2 = get_matrix(v12, v13, u12, u13)
    delta = v1 - complex(m1.real * p1.real + m1.imag * p1.imag,
                         m2.real * p1.real + m2.imag * p1.imag)
    rotated = complex(m1.real * z.real + m1.imag * z.imag,
                      m2.real * z.real + m2.imag * z.imag)
    return pos_lookup[mid], rotated + delta
