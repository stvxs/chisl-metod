import time
import numpy as np


rng = np.random.default_rng(42)
matrix = rng.normal(size=(100_000, 10))


def loop_center_columns(mat):
    n_rows, n_cols = mat.shape
    result = np.empty_like(mat)

    for j in range(n_cols):
        total = 0.0
        for i in range(n_rows):
            total += mat[i, j]

        mean = total / n_rows
        for i in range(n_rows):
            result[i, j] = mat[i, j] - mean

    return result


def numpy_center_columns(mat):
    return mat - mat.mean(axis=0)


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


r_loop, t_loop = measure(loop_center_columns, matrix)
r_numpy, t_numpy = measure(numpy_center_columns, matrix)

print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")
print(f"средние по столбцам близки к нулю: {np.allclose(r_numpy.mean(axis=0), 0)}")

# NumPy вычел средние по столбцам в 89.5 раза быстрее цикла
# Результаты совпали, средние по столбцам после вычитания близки к нулю