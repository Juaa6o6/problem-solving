def solution(myString, pat):
    return int(''.join(['B' if p == 'A' else 'A' for p in pat]) in myString)