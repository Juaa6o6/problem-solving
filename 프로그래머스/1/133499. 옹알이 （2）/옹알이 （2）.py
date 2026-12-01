def solution(bab):
    ans = 0
    words = ["aya", "ye", "woo", "ma"]
    
    for b in bab:
        i, prev=0, ''
        while i < len(b):
            word = next((w for w in words if b.startswith(w, i)), None)
            if word == None or word == prev:
                break
            i += len(word)
            prev = word
        if i == len(b):
            ans += 1
            
    return ans