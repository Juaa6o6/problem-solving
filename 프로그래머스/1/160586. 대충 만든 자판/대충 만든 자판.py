def solution(keymap, targets):
    ans = []
    for target in targets:
        cnt = 0
        for t in target:
            Min = 10000
            fail = True
            for key in keymap:
                if t in key:
                    Min = min(key.index(t) + 1, Min)
                    fail = False

            if fail:
                break

            cnt += Min
        if not fail: ans.append(cnt)
        else: ans.append(-1)

    return ans