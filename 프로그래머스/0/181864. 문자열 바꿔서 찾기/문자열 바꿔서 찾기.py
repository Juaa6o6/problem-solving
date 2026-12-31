def solution(myString, pat):
    ans = ''
    for ms in myString:
        if ms == 'A':
            ans += 'B'
        else:
            ans += 'A'
    return 1 if pat in ans else 0