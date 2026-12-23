def solution(n, lost, reserve):
    stu = {}
    for i in range(1, n + 1):
        stu[i] = stu.get(i, 0) + 1
    for l in lost:
        if not l in reserve:
            stu[l] -= 1
    reserve.sort()
    for r in reserve:
        if not r in lost:
            if stu[r] == 0:
                stu[r] += 1
            elif r - 1 > 0 and stu[r - 1] == 0:
                stu[r - 1] += 1
            elif r + 1 <= n and stu[r + 1] == 0:
                stu[r + 1] += 1

    return sum(stu.values())