from typing import List, Any


def calc_instructions(data) -> int:
    count = 0
    for line in data:
        for i in range(len(line)):
            prefix = list(line[:i+1])
            suffix = list(line[i+1:])
            for idx, s_code in enumerate(suffix):
                p_code = prefix[idx % len(prefix)]
                if s_code == '?':
                    continue
                if p_code == '?':
                    prefix[idx % len(prefix)] = s_code
                    continue
                if p_code == s_code:
                    continue
                break
            else:
                count += len(prefix)
                break
    return count


def process(data: List[str]) -> (Any, Any):
    r1, r2 = calc_instructions(data), calc_instructions([''.join(data)])
    return r1, r2
