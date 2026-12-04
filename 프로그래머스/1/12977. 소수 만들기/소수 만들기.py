from itertools import combinations

def sosu(n):

    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def solution(nums):

    return sum(sosu(sum(s)) for s in combinations(nums, 3))