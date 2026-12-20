def solution(lottos, win_nums):
    win = [6, 6, 5, 4, 3, 2, 1]
    luck = lottos.count(0)
    hit = sum(num in win_nums for num in lottos)
    return [win[hit+luck], win[hit]]