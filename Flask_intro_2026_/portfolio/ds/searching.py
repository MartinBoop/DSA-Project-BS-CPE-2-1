from math import isqrt


def _cmp(x, target):
    return (x > target) - (x < target)


def _recorder(steps):
    if steps is None:
        return lambda **step: None
    return lambda **step: steps.append(step)


def linear_search(a, target, steps=None):
    rec, c = _recorder(steps), 0
    for i, x in enumerate(a):
        c += 1
        r = _cmp(x, target)
        rec(k='c', i=i, r=r)
        if r == 0:
            rec(k='f', i=i)
            return i, c
    rec(k='x')
    return -1, c


def binary_search(a, target, steps=None):
    rec, c = _recorder(steps), 0
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        c += 1
        r = _cmp(a[mid], target)
        rec(k='c', i=mid, r=r, lo=lo, hi=hi)
        if r == 0:
            rec(k='f', i=mid)
            return mid, c
        if r < 0:
            lo = mid + 1
        else:
            hi = mid - 1
    rec(k='x', lo=lo, hi=hi)
    return -1, c


def jump_search(a, target, steps=None):
    """a must be sorted ascending. Jumps ahead sqrt(n) at a time, then scans."""
    rec, c, n = _recorder(steps), 0, len(a)
    step = max(isqrt(n), 1)
    prev, nxt = 0, step
    while prev < n:
        probe = min(nxt, n) - 1
        c += 1
        r = _cmp(a[probe], target)
        rec(k='j', i=probe, r=r)
        if r == 0:
            rec(k='f', i=probe)
            return probe, c
        if r > 0:                       # overshot: the target is in this block
            for i in range(prev, probe):
                c += 1
                r = _cmp(a[i], target)
                rec(k='c', i=i, r=r, lo=prev, hi=probe - 1)
                if r == 0:
                    rec(k='f', i=i)
                    return i, c
                if r > 0:
                    break
            break
        prev, nxt = nxt, nxt + step
    rec(k='x')
    return -1, c


SEARCHERS = {
    'linear': ('Linear search', linear_search, False),
    'binary': ('Binary search', binary_search, True),
    'jump': ('Jump search', jump_search, True),
}
# third item: True when the list has to be sorted first
