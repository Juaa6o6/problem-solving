def solution(X, Y):
    ans = ""
    for n in "9876543210":
        ans += n * min(X.count(n), Y.count(n))
    
    if not ans:
        return "-1"
    if ans[0] == "0":
        return "0"
    return ans