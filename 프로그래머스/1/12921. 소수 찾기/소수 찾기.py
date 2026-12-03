def solution(n):
    ch = [True] * (n+1)
    for i in range(2, n+1):
        j = 2
        if ch[i] == True:
            while i*j <= n:
                ch[i*j] = False
                j += 1

    return sum(ch) - 2