def solution(keymap, targets):
    press = {}
    for key in keymap:
        for i, k in enumerate(key):
            if k not in press or i + 1 < press[k]:
                press[k] = i + 1

    ans = []
    for target in targets:
        total = 0
        for t in target:
            if t not in press:
                total = -1
                break
            total += press[t]

        ans.append(total)

    return ans