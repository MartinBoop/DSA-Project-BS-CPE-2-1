class Item:
    __slots__ = ('v', 'id', 'desc')

    def __init__(self, v, id, desc=False):
        self.v, self.id, self.desc = v, id, desc

    def __lt__(self, other):
        return other.v < self.v if self.desc else self.v < other.v

    def __gt__(self, other):
        return other < self

    def __le__(self, other):
        return not other < self

    def __ge__(self, other):
        return not self < other


def _recorder(steps):
    if steps is None:
        return lambda *step: None
    return lambda *step: steps.append(list(step))


def _writer(steps, a):
    if steps is None:
        return lambda i, item: None
    view = [x.id for x in a]

    def write(i, item):
        if view[i] != item.id:
            view[i] = item.id
            steps.append(['w', i, item.id])
    return write


def bubble_sort(a, steps=None):
    a, n, c = list(a), len(a), 0
    rec = _recorder(steps)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            c += 1
            rec('c', j, j + 1)
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                rec('s', j, j + 1)
                swapped = True
        rec('d', n - 1 - i)
        if not swapped:
            break
    rec('all')
    return a, c


def selection_sort(a, steps=None):
    a, n, c = list(a), len(a), 0
    rec = _recorder(steps)
    for i in range(n):
        m = i
        rec('p', m)
        for j in range(i + 1, n):
            c += 1
            rec('c', j, m)
            if a[j] < a[m]:
                m = j
                rec('p', m)
        if m != i:
            a[i], a[m] = a[m], a[i]
            rec('s', i, m)
        rec('d', i)
    rec('all')
    return a, c


def insertion_sort(a, steps=None):
    a, c = list(a), 0
    rec = _recorder(steps)
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0:
            c += 1
            rec('c', j, j + 1)          # the key sits at j + 1
            if a[j] > key:
                a[j + 1] = a[j]
                rec('s', j, j + 1)      # shifting right = the key moves left
                j -= 1
            else:
                break
        a[j + 1] = key
    rec('all')
    return a, c


def merge_sort(a, steps=None):
    a, c = list(a), [0]
    rec, write = _recorder(steps), _writer(steps, a)

    def sort(xs, lo):
        if len(xs) <= 1:
            return xs
        mid = len(xs) // 2
        left, right = sort(xs[:mid], lo), sort(xs[mid:], lo + mid)
        out, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            c[0] += 1
            rec('c', lo + i, lo + mid + j)
            if left[i] <= right[j]:
                out.append(left[i]); i += 1
            else:
                out.append(right[j]); j += 1
        out += left[i:] + right[j:]
        for k, x in enumerate(out):
            write(lo + k, x)
        return out

    result = sort(a, 0)
    rec('all')
    return result, c[0]


def quick_sort(a, steps=None):
    a, c = list(a), [0]
    rec, write = _recorder(steps), _writer(steps, a)

    def sort(xs, lo):
        if not xs:
            return xs
        if len(xs) == 1:
            rec('d', lo)
            return xs
        pivot_pos = lo + len(xs) // 2
        pivot = xs[len(xs) // 2]
        rec('p', pivot_pos)
        less, equal, more = [], [], []
        for k, x in enumerate(xs):
            c[0] += 1
            rec('c', lo + k, pivot_pos)
            if x < pivot:
                less.append(x)
            elif x > pivot:
                more.append(x)
            else:
                equal.append(x)
        for k, x in enumerate(less + equal + more):
            write(lo + k, x)
        for k in range(len(equal)):
            rec('d', lo + len(less) + k)
        left = sort(less, lo)
        right = sort(more, lo + len(less) + len(equal))
        return left + equal + right

    result = sort(a, 0)
    rec('all')
    return result, c[0]


ALGORITHMS = {
    'bubble': ('Bubble sort', bubble_sort),
    'selection': ('Selection sort', selection_sort),
    'insertion': ('Insertion sort', insertion_sort),
    'merge': ('Merge sort', merge_sort),
    'quick': ('Quick sort', quick_sort),
}


def run(key, values, descending=False, animate=True):
    """Sort `values`. Returns (name, sorted_values, comparisons, steps)."""
    name, func = ALGORITHMS[key]
    items = [Item(v, i, descending) for i, v in enumerate(values)]
    steps = [] if animate else None
    result, comparisons = func(items, steps)
    return name, [x.v for x in result], comparisons, steps


def bar_heights(values):
    n = len(values)
    try:
        lo, hi = min(values), max(values)
        if not all(isinstance(v, (int, float)) for v in values):
            raise TypeError
        if lo == hi:
            return [60.0] * n
        return [round(14 + 86 * float(v - lo) / float(hi - lo), 1) for v in values]
    except (TypeError, OverflowError):
        ranks = {v: r for r, v in enumerate(sorted(set(values)))}
        top = max(len(ranks) - 1, 1)
        return [round(14 + 86 * ranks[v] / top, 1) if len(ranks) > 1 else 60.0
                for v in values]
