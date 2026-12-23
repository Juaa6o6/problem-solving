def solution(n, lost, reserve):
    l_set = set(lost) - set(reserve)
    r_set = set(reserve) - set(lost)
    
    stu = [1] * (n + 2)
    for l in l_set:
        stu[l] -= 1
    
    for r in sorted(r_set):
        if stu[r - 1] == 0:
            stu[r - 1] += 1
        elif stu[r + 1] == 0:
            stu[r + 1] += 1
    
    return sum(stu[1:n+1])