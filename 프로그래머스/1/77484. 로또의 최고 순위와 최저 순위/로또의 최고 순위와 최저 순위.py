def solution(lottos, win_nums):
    win = {6: 1, 5: 2, 4: 3, 3: 4, 2: 5, 1: 6, 0: 6}
    luck = lottos.count(0)
    cnt = 0
    for num in lottos:
        if num in win_nums: cnt += 1
    return [win[cnt+luck], win[cnt]]