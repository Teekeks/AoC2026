from typing import List, Any


def process(data: List[str]) -> (Any, Any):
    r1, r2 = 0, 0
    trees = {x + y * 1j for y, row in enumerate(data) for x, cell in enumerate(row) if cell == '#'}
    for t1 in trees:
        for t2 in trees:
            if (dist := t2 - t1).real <= 0 or dist.imag < 0:
                continue
            if t1 + (v := dist * 1j) in trees and t2 + v in trees:
                if dist.imag == 0:
                    r1 += 1
                r2 += 1
    return r1, r2
