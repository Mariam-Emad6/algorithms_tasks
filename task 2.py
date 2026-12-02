import time, random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def insertion_sort(a):
    a = a[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

def quick_sort(a):
    if len(a) <= 1:
        return a
    p = random.choice(a)  # random pivot avoids worst case on sorted data
    less = [x for x in a if x < p]
    equal = [x for x in a if x == p]
    more = [x for x in a if x > p]
    return quick_sort(less) + equal + quick_sort(more)

ALGOS = {
    "Insertion": insertion_sort,
    "Merge": merge_sort,
    "Quick": quick_sort,
    "Python sorted()": sorted,
}
SIZES = [1000, 5000, 10000, 50000, 100000]
INSERTION_MAX = 10000  # insertion sort is O(n^2): too slow above this

def make_data(kind, n):
    data = list(range(n))
    if kind == "Sorted":
        return data
    if kind == "Reversed":
        return data[::-1]
    random.shuffle(data)
    return data

def timeit(func, data):
    t = time.perf_counter()
    func(data)
    return time.perf_counter() - t

kinds = ["Sorted", "Reversed", "Random"]
results = {k: {name: [] for name in ALGOS} for k in kinds}
random.seed(1)
for kind in kinds:
    for n in SIZES:
        data = make_data(kind, n)
        for name, func in ALGOS.items():
            if name == "Insertion" and n > INSERTION_MAX:
                results[kind][name].append(None)
                continue
            results[kind][name].append(timeit(func, data))
        row = results[kind]
        print(kind, n, {k: (round(v[-1], 4) if v[-1] is not None else "skipped") for k, v in row.items()})

fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
for ax, kind in zip(axes, kinds):
    for name, times in results[kind].items():
        xs = [n for n, t in zip(SIZES, times) if t is not None]
        ys = [t for t in times if t is not None]
        ax.plot(xs, ys, marker="o", label=name)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_title(kind + " data")
    ax.set_xlabel("n"); ax.set_ylabel("time (seconds)")
    ax.grid(True, alpha=0.3)
axes[0].legend()
plt.tight_layout()
plt.savefig("sorting_benchmark.png", dpi=120)
print("Saved sorting_benchmark.png")