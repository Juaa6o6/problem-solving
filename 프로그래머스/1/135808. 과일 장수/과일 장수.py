def solution(k, m, score):
    ans = 0
    score.sort(reverse=True)
    i = 0
    while i < len(score) - m + 1:
        ans += min(score[i:i+m]) * m
        i += m
        
    return ans