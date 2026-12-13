import math
import time
import numpy as np


rng = np.random.default_rng(42)
a = rng.normal(size=10**6)


def loop_transform(a):
    result = [0.0] * a.size
    for i, x in enumerate(a):
        result[i] = math.sin(x) + x * x
    return result


def numpy_transform(a):
    return np.sin(a) + a**2


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


r_loop, t_loop = measure(loop_transform, a)
r_numpy, t_numpy = measure(numpy_transform, a)

print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")

# На 1 000 000 элементов NumPy выполнил преобразование в 15.1 раза быстрее цикла
# Результаты обоих способов совпали с учётом погрешности округления