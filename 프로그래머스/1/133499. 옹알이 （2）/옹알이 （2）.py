def check(c):
    for j in range(1, len(c)):
        if c[j-1] == c[j]:
            return False
    
    return True
                
    
def solution(bab):
    ans = 0
    baby = [0, "aya", "ye", "woo", "ma"]
    for b in range(len(bab)):
        for i in range(1, 5):
            bab[b] = bab[b].replace(baby[i], str(i))
        
        if bab[b].isdigit():
            if check(bab[b]):
                ans += 1
    return ans