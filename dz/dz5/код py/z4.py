import time
import numpy as np

rng = np.random.default_rng(42)
a = rng.normal(size=10**6)

def loop_clip(a):
    result = [0.0] * a.size

    for i, x in enumerate(a):
        if x < 0:
            result[i] = 0.0
        elif x > 1:
            result[i] = 1.0
        else:
            result[i] = x

    return result


def numpy_clip(a):
    return np.clip(a, 0, 1)


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


r_loop, t_loop = measure(loop_clip, a)
r_numpy, t_numpy = measure(numpy_clip, a)
changed = np.sum((a < 0) | (a > 1))

print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.array_equal(r_loop, r_numpy)}")
print(f"изменено элементов: {changed} из {a.size}")

# На 1 000 000 элементов NumPy выполнил замену в 57.1 раза быстрее цикла
# Результаты обоих способов совпали. Изменено 658924 элементов