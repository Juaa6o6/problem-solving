def solution(survey, choices):
    point = {t:0 for t in 'RTCFJMAN'}
    
    for s, c in zip(survey, choices):
        if c < 4:
            point[s[0]] += 4 - c
        else:
            point[s[1]] += c - 4
            
    ans = ''
    for a, b in ('RT', 'CF', 'JM', 'AN'):
        if point[a] >= point[b]:
            ans += a
        else:
            ans += b
        
    return ans