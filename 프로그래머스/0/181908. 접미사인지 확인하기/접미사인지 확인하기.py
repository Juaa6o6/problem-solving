def solution(mystr, is_suffix):
    for i in range(len(mystr)):
        if mystr[i:] == is_suffix:
            return 1
    return 0