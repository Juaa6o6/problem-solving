def solution(X, Y):
    xd, yd = {}, {}
    for x in X:
        xd[x] = xd.get(x, 0) + 1
    for y in Y:
        yd[y] = yd.get(y, 0) + 1
    nd = {k: min(xd[k], yd[k]) for k in xd.keys() & yd.keys()}
    
    nl = []
    for k, v in nd.items():
        nl += [k] * v
    nl.sort(reverse=True)
    
    if not nl:
        return "-1"
    if nl[0] == "0": 
        return "0"
    return ''.join(nl)