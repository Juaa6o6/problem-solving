from collections import Counter

def solution(X, Y):
    nd = Counter(X) & Counter(Y)
    
    nl = sorted(nd.elements(), reverse=True)
    
    if not nl:
        return "-1"
    if nl[0] == "0": 
        return "0"
    return ''.join(nl)