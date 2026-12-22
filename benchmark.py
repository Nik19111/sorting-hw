"""Замер времени и график для трёх простых сортировок.

Запуск: python benchmark.py
Результаты: benchmark_results.txt, benchmark.png
"""
import random
import time

import matplotlib.pyplot as plt

from sorting_algorithms import bubble_sort, selection_sort, insertion_sort

SIZES = [100, 200, 500, 1000, 2000, 5000]
REPEATS = 3

ALGORITHMS = {
    "Пузырьком": bubble_sort,
    "Выбором": selection_sort,
    "Вставками": insertion_sort,
}


def measure(func, arr, repeats=REPEATS):
    """Среднее время работы функции на копиях массива arr."""
    total = 0.0
    for _ in range(repeats):
        data = arr[:]
        start = time.perf_counter()
        func(data)
        total += time.perf_counter() - start
    return total / repeats


def main():
    results = {name: [] for name in ALGORITHMS}
    print("n; bubble; selection; insertion (сек)")
    for n in SIZES:
        arr = [random.randint(1, 10**6) for _ in range(n)]
        times = [measure(func, arr) for func in ALGORITHMS.values()]
        for name, t in zip(results, times):
            results[name].append(t)
        print(f"{n}; " + "; ".join(f"{t:.4f}" for t in times))

    with open("benchmark_results.txt", "w", encoding="utf-8") as f:
        f.write("Замеры времени сортировок (случайные списки, среднее по "
                f"{REPEATS} запускам)\n")
        f.write("Формат: размер; bubble_sort; selection_sort; insertion_sort "
                "(секунды)\n\n")
        for n, times in zip(SIZES, zip(*results.values())):
            f.write(f"{n}; " + "; ".join(f"{t:.4f}" for t in times) + "\n")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    for name, times in results.items():
        ax1.plot(SIZES, times, "o-", label=name)
        ax2.plot(SIZES, times, "o-", label=name)
    ax1.set_xlabel("Размер списка n")
    ax1.set_ylabel("Время, с")
    ax1.set_title("Обычные оси")
    ax1.grid(alpha=0.3)
    ax1.legend()
    ax2.set_xscale("log")
    ax2.set_yscale("log")
    ax2.set_xlabel("Размер списка n (log)")
    ax2.set_ylabel("Время, с (log)")
    ax2.set_title("Логарифмические оси")
    ax2.grid(alpha=0.3, which="both")
    ax2.legend()
    fig.suptitle("Сравнение времени сортировки пузырьком, выбором и вставками",
                 y=1.02)
    fig.tight_layout()
    fig.savefig("benchmark.png", dpi=150, bbox_inches="tight")
    print("Сохранено: benchmark_results.txt, benchmark.png")


if __name__ == "__main__":
    main()
