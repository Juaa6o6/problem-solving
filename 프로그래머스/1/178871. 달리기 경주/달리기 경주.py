def solution(players, callings):
    rank = {k: i for i, k in enumerate(players)}
    
    for c in callings:
        idx = rank[c]

        rank[c] -= 1
        rank[players[idx - 1]] += 1
        
        players[idx - 1], players[idx] = players[idx], players[idx - 1]

    return players