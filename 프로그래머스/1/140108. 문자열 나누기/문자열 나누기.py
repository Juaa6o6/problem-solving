def solution(s):
    lst = []
    i, j = 0, 0
    cx, nx = 0, 0

    while j < len(s):
        x = s[i]
        c = s[j]
        if x == c:
            cx += 1
        else:
            nx += 1

        if cx == nx:
            lst.append(s[i:j + 1])
            i = j + 1
            cx, nx = 0, 0

        j += 1

    if i != j:
        lst.append(s[i:])

    return len(lst)