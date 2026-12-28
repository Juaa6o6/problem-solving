def solution(data, ext, val_ext, sort_by):
    idx = {"code": 0, "date": 1, "maximum": 2, "remain": 3}
    e, s = idx[ext], idx[sort_by]
    return sorted([el for el in data if el[e] < val_ext], key=lambda x: x[s])