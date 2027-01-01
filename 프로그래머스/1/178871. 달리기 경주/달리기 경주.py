def solution(players, callings):
    rank = {v: i for i, v in enumerate(players)}
    
    for c in callings:
        idx = rank[c]
        pre = players[idx - 1]
        
        players[idx - 1] = c
        players[idx] = pre
        
        rank[c] = rank.get(c) - 1
        rank[pre] = rank.get(pre) + 1
        
    return players