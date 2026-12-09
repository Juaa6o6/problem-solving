from string import ascii_lowercase

def solution(s, skip, index):
    alpha = [a for a in ascii_lowercase if a not in skip]
    pos = {c:i for i, c in enumerate(alpha)}
    
    return ''.join(alpha[(pos[st] + index) % len(alpha)] for st in s)