def solution(w, b):
    ans = 0
    while min(w) < min(b) or max(w) < max(b):
        if b[0] > b[1]:
            b[0] //= 2
        else:
            b[1] //= 2
        
        ans += 1
    return ans