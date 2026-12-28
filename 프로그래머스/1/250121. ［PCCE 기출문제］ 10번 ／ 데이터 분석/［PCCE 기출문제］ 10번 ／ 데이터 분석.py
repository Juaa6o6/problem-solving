def solution(data, ext, val_ext, sort_by):
    idx = {"code": 0, "date": 1, "maximum": 2, "remain": 3}
    return sorted([el for el in data if el[idx[ext]] < val_ext], key=lambda x: x[idx[sort_by]])