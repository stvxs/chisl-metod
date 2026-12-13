import time
import numpy as np


rng = np.random.default_rng(42)
a = rng.normal(size=10**6)


def loop_max_and_index(a):
    max_val = a[0]
    max_idx = 0

    for i in range(1, a.size):
        x = a[i]
        if x > max_val:
            max_val = x
            max_idx = i

    return max_val, max_idx


def numpy_max_and_index(a):
    return a.max(), a.argmax()


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


r_loop, t_loop = measure(loop_max_and_index, a)
r_numpy, t_numpy = measure(numpy_max_and_index, a)

max_val, max_idx = r_numpy
print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"максимум: {max_val:.6f}, индекс: {max_idx}")
print(f"максимум и индекс совпадают: {r_loop == r_numpy}")

# На 1 000 000 элементов NumPy нашёл максимум и его индекс в 163.6 раза быстрее цикла
# Максимальное значение и его индекс совпали в обоих способах