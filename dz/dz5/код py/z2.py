import time
from math import sqrt
import numpy as np


rng = np.random.default_rng(42)
n = 10**6
a = rng.normal(size=n)


def loop_mean_std(a):
    total = 0.0
    total_sq = 0.0

    for x in a:
        total += x
        total_sq += x * x

    mean = total / a.size
    variance = total_sq / a.size - mean**2
    return mean, sqrt(variance)


def numpy_mean_std(a):
    return a.mean(), a.std()


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


(mean_loop, std_loop), t_loop = measure(loop_mean_std, a)
(mean_numpy, std_numpy), t_numpy = measure(numpy_mean_std, a)

print(f"цикл:      {t_loop * 1000:10.2f} мс")
print(f"NumPy:     {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")

tol = 1e-12
mean_diff = abs(mean_loop - mean_numpy)
std_diff = abs(std_loop - std_numpy)

print(f"среднее: цикл = {mean_loop:.15f}, NumPy = {mean_numpy:.15f}")
print(f"std:     цикл = {std_loop:.15f}, NumPy = {std_numpy:.15f}")
print(f"разница для среднего: {mean_diff:.3e}, совпадает: {mean_diff <= tol}")
print(f"разница для std:      {std_diff:.3e}, совпадает: {std_diff <= tol}")

# NumPy вычисляет среднее и стандартное отклонение быстрее цикла
# Результаты обоих способов совпадают с точностью до 1e-12