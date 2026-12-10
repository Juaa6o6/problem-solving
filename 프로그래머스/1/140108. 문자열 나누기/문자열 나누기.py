def solution(s):
    cnt = 0
    same = diff = 0
    
    for c in s:
        if same == 0:
            x = c
            
        if x == c:
            same += 1
        else:
            diff += 1
            
        if same == diff:
            cnt += 1
            same = diff = 0
            
    if same:
        cnt += 1

    return cnt