def solution(k, m, score):
    ans, i = 0, 0
    score.sort(reverse=True)
    while i < len(score) - m + 1:
        ans += score[i + m -1] * m
        i += m
        
    return ans