def solution(N, stages):
    fail = {}
    reached = len(stages)
    for i in range(1, N + 1):
        c = stages.count(i)
        fail[i] = c / reached if reached else 0
        reached -= c

    return sorted(fail, key=lambda x: -fail[x])