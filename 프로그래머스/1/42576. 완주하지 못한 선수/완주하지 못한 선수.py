from collections import Counter

def solution(part, comp):
    cnt = Counter(part) - Counter(comp)
    return next(iter(cnt))
        