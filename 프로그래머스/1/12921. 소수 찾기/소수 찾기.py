def solution(n):
    ch = [True] * (n+1)
    ch[0] = ch[1] = False
    for i in range(2, int(n ** 0.5)+1):
        if ch[i]:
            ch[i*i::i] = [False] * len(range(i*i, n+1, i))

    return sum(ch)