def solution(part, comp):
    part.sort()
    comp.sort()
    comp.append('0')
    for i in range(len(part)):
        if part[i] != comp[i]:
            return part[i]