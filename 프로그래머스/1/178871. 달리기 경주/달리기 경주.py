def solution(players, callings):
    rank = {k: i for i, k in enumerate(players)}
    
    for c in callings:
        idx = rank[c]
        pre = players[idx - 1]
        
        players[idx - 1] = c
        players[idx] = pre
        
        rank[c] = idx - 1
        rank[pre] = idx
        
    return players