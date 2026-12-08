def solution(board, h, w):
    target = board[h][w]
    n = len(board)
    cnt = 0
    
    dh = [0, -1, 1, 0]
    dw = [-1, 0, 0, 1]
    
    for i in range(4):
        c = dh[i] + h
        r = dw[i] + w
        if 0 <= c < n and 0 <= r < n:
            if target == board[c][r]:
                cnt += 1
        
    return cnt 