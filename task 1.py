
import random
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def insertion_sort(a):
    a = a[:]
    comps = shifts = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comps += 1
            if a[j] > key:
                a[j + 1] = a[j]
                shifts += 1
                j -= 1
            else:
                break
        a[j + 1] = key
    return a, comps, shifts

def merge_sort(a):
    if len(a) <= 1:
        return a[:], 0
    mid = len(a) // 2
    l, cl = merge_sort(a[:mid])
    r, cr = merge_sort(a[mid:])
    out, i, j, c = [], 0, 0, 0
    while i < len(l) and j < len(r):
        c += 1
        if l[i] <= r[j]:
            out.append(l[i]); i += 1
        else:
            out.append(r[j]); j += 1
    out += l[i:] + r[j:]
    return out, cl + cr + c

def make_input(kind, n):
    if kind == "sorted":
        return list(range(n))
    if kind == "reverse":
        return list(range(n, 0, -1))
    return random.sample(range(n * 10), n)

SIZES = [100, 250, 500, 1000, 2000, 3000, 4000, 5000]
KINDS = ["sorted", "reverse", "random"]
REPEATS = 3


def main():
    random.seed(42)
    res = {k: {"n": [], "time": [], "comps": [], "shifts": [], "merge": []} for k in KINDS}
    for kind in KINDS:
        for n in SIZES:
            reps = REPEATS if kind == "random" else 1
            t = c = s = m = 0
            for _ in range(reps):
                data = make_input(kind, n)
                t0 = time.perf_counter()
                out, ci, si = insertion_sort(data)
                t += time.perf_counter() - t0
                assert out == sorted(data)
                c += ci; s += si
                m += merge_sort(data)[1]
            t, c, s, m = t/reps, c/reps, s/reps, m/reps
            r = res[kind]
            r["n"].append(n); r["time"].append(t); r["comps"].append(c)
            r["shifts"].append(s); r["merge"].append(m)
            print(kind, n, round(t, 5), int(c), int(s), int(m))

    fig, ax = plt.subplots(1, 2, figsize=(13, 5))
    for kind in KINDS:
        ax[0].plot(res[kind]["n"], res[kind]["time"], marker="o", label=kind)
    ax[0].set_title("Running time vs n")
    ax[0].set_xlabel("n"); ax[0].set_ylabel("time (s)"); ax[0].legend()

    ns = SIZES
    for kind in KINDS:
        ax[1].plot(ns, res[kind]["comps"], marker="o", label="insertion " + kind)
    ax[1].plot(ns, res["random"]["merge"], "k--", marker="s", label="merge sort")
    ax[1].plot(ns, ns, ":", color="gray", label="O(n)")
    ax[1].plot(ns, [n*n/2 for n in ns], ":", color="red", label="O(n^2)")
    ax[1].set_yscale("log")
    ax[1].set_title("Comparisons vs n")
    ax[1].set_xlabel("n"); ax[1].set_ylabel("comparisons"); ax[1].legend()
    plt.tight_layout()
    plt.savefig("insertion_sort_plot.png", dpi=150)

if __name__ == "__main__":
    main()
