def solution(survey, choices):
    char = [{'R': 0, 'T': 0}, {'C': 0, 'F': 0}, {'J': 0, 'M': 0}, {'A': 0, 'N': 0}]
    score = {1: -3, 2: -2, 3: -1, 4: 0, 5: 1, 6: 2, 7: 3}
    ans = ''
    
    for s, c in zip(survey, choices):
        sc = score[c]
        if s == 'RT' or s == 'TR':
            i = 0
        elif s == 'CF' or s == 'FC':
            i = 1
        elif s == 'JM' or s == 'MJ':
            i = 2
        elif s == 'NA' or s == 'AN':
            i = 3
        ch = s[0] if sc <= 0 else s[1]
        char[i][ch] += abs(sc)
        
    return ''.join([max(cr, key=cr.get) for cr in char])