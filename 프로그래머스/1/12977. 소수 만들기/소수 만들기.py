from itertools import combinations

def sosu(n):

    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return 0
    return 1

def solution(nums):
    cnt = 0

    for s in list(combinations(nums, 3)):
        if sosu(sum(s)):
            cnt += 1

    return cnt