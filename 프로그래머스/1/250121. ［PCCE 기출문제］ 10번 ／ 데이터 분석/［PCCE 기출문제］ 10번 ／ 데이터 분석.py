def solution(data, ext, val_ext, sort_by):
    order = ["code", "date", "maximum", "remain"]
    val = order.index(ext)
    by = order.index(sort_by)
    ans = []
    for el in data:
        if el[val] < val_ext:
            ans.extend([el])
        
    return sorted(ans, key=lambda x: x[by])