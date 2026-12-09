def solution(s, skip, index):
    ans = ''
    skip = list(map(ord, skip))
    for st in s:
        now = ord(st)
        cnt = index
        while 0 < cnt:
            now += 1
            if ord('z') < now: now = (now - ord('a')) % (ord('z') - ord('a') + 1) + ord('a')
            if now in skip:
                continue
            cnt -= 1
        ans += chr(now)
    return ans