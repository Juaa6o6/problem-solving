def solution(keymap, targets):
    ans = []
    for target in targets:
        cnt = 0
        for t in target:
            best = 10000
            fail = True
            for key in keymap:
                be = key.find(t)
                if be != -1:
                    best = min(be + 1, best)
                    fail = False

            if fail:
                break

            cnt += best

        ans.append(-1 if fail else cnt)

    return ans