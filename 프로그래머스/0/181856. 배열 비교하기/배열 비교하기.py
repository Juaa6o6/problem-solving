def solution(arr1, arr2):
    o, t = len(arr1), len(arr2)
    os, ts = sum(arr1), sum(arr2)
    
    if o > t:
        return 1
    elif o < t:
        return -1
    else:
        if os > ts:
            return 1
        elif os < ts:
            return -1
        else:
            return 0