def solution(mystr, s):
    if mystr[-len(s):] == s: return 1
    return 0