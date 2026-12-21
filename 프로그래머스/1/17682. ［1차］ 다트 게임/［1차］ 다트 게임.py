def solution(dartResult):
    ans = []
    now = 0
    for idx, dart in enumerate(dartResult):
        if dart.isdigit():
            if dart == '0' and idx > 0 and dartResult[idx-1] == '1':
                now = 10
            else:
                ans.append(now)
                now = int(dart)
        elif dart == 'S': pass
        elif dart == 'D':
            now **= 2
        elif dart == 'T':
            now **= 3
        elif dart == '*':
            now *= 2
            ans[-1] *= 2
        elif dart == '#':
            now *= -1

    ans.append(now)

    return sum(ans)