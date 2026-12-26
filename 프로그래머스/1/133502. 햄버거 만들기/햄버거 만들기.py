def solution(ingred):
    s = []
    cnt = 0
    for x in ingred:
        s.append(x)
        if s[-4:] == [1, 2, 3, 1]:
            del s[-4:]
            cnt += 1

    return cnt