def solution(part, comp):
    count = {}
    
    for name in part:
        count[name] = count.get(name, 0) + 1
    for name in comp:
        count[name] -= 1
    
    for name, c in count.items():
        if c > 0:
            return name
        