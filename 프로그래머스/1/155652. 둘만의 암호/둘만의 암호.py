def solution(s, skip, index):
    ans = ''
    skip = set(map(ord, skip))
    alpha = [chr(i) for i in range(ord('a'), ord('z')+1) if i not in skip]
    
    for st in s:
        ans += alpha[(alpha.index(st) + index) % len(alpha)] 
        
    return ans