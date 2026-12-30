def solution(survey, choices):
    char = {'R': 0, 'T': 0, 'C': 0, 'F': 0, 'J': 0, 'M': 0, 'A': 0, 'N': 0}
    score = {1: -3, 2: -2, 3: -1, 4: 0, 5: 1, 6: 2, 7: 3}
    ans = ''
    
    for s, c in zip(survey, choices):
        sc = score[c]
        ch = s[0] if sc <= 0 else s[1]
        char[ch] += abs(sc)
    
    if char['R'] >= char['T']:
        ans += 'R'
    else:
        ans += 'T'
    if char['C'] >= char['F']:
        ans += 'C'
    else:
        ans += 'F'
    if char['J'] >= char['M']:
        ans += 'J'
    else:
        ans += 'M'
    if char['A'] >= char['N']:
        ans += 'A'
    else:
        ans += 'N'
        
    return ans