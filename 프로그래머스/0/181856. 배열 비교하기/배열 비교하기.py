def solution(arr1, arr2):
    o, t = len(arr1), len(arr2)
    os, ts = sum(arr1), sum(arr2)
    
    return ((o > t) - (t > o)) or ((os > ts) - (ts > os))