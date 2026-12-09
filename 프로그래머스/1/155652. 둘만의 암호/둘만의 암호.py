def solution(s, skip, index):
    ans = ''
    skip = set(map(ord, skip))
    alpha = [chr(i) for i in range(ord('a'), ord('z')+1) if i not in skip]
    pos = {c:i for i, c in enumerate(alpha)}
    
    for st in s:
        ans += alpha[(pos[st] + index) % len(alpha)] 
        
    return ans