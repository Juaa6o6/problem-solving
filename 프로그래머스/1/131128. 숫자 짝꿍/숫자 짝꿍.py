def solution(X, Y):
    ans = ""
    for n in range(9, -1, -1):
        ans += str(n) * min(X.count(str(n)), Y.count(str(n)))
    
    if not ans:
        return "-1"
    if ans[0] == "0":
        return "0"
    return ans