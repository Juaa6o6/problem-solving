def solution(data, ext, val_ext, sort_by):
    order = ["code", "date", "maximum", "remain"]
    val = order.index(ext)
    by = order.index(sort_by)
    return sorted([el for el in data if el[val] < val_ext], key=lambda x: x[by])