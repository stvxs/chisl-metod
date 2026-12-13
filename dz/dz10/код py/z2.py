import numpy as np


def print_augmented(A, b, title=""):
    """Печатает расширенную матрицу [A | b]."""
    if title:
        print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = "  ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")


def gauss_solve(A, b, verbose=True, eps=1e-12, *, pivoting=True,
                return_swaps=False):
    """Решает СЛАУ методом Гаусса. По запросу возвращает число перестановок."""
    A = [row[:] for row in A]
    b = b[:]
    n = len(A)
    swaps = 0

    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b]")

    # Прямой ход
    for k in range(n):
        # В варианте без pivoting используем текущую строку.
        pivot = max(range(k, n), key=lambda i: abs(A[i][k])) if pivoting else k
        if abs(A[pivot][k]) < eps:
            raise ValueError(f"Шаг {k + 1}: ведущий элемент меньше eps")

        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
            swaps += 1
            if verbose:
                print(f"\nШаг {k + 1}: меняем строки {k + 1} и {pivot + 1}")
                print_augmented(A, b)

        if verbose:
            print(f"\nШаг {k + 1}: ведущий элемент = {A[k][k]:.4f}")
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            if verbose:
                print(f"R{i + 1} = R{i + 1} − ({factor:.4f}) · R{k + 1}")
                print_augmented(A, b)

    # Обратная подстановка
    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i + 1} = ({b[i]:.4f} − ({s:.4f})) / "
                  f"{A[i][i]:.4f} = {x[i]:.4f}")

    return (x, swaps) if return_swaps else x


systems = {
    "A": [[10, 2, 1], [1, 8, 2], [2, 1, 12]],
    "B": [[1, 2, 10], [2, 8, 1], [12, 1, 2]],
}
b = [13, 11, 15]
b_np = np.array(b, dtype=float)
summary = []

for name, A in systems.items():
    A_np = np.array(A, dtype=float)
    print_augmented(A, b, f"Система {name}")
    print("Диагональное преобладание по строкам:")
    comparisons = []
    for i, row in enumerate(A):
        diagonal = abs(row[i])
        off_diagonal = sum(abs(value) for j, value in enumerate(row) if j != i)
        dominates = diagonal > off_diagonal
        comparisons.append(dominates)
        print(f"  Строка {i + 1}: {diagonal} > {off_diagonal}: {dominates}")

    determinant = np.linalg.det(A_np)
    rank = np.linalg.matrix_rank(A_np)
    condition = np.linalg.cond(A_np)
    reference = np.linalg.solve(A_np, b_np)
    print(f"det(A) = {determinant:.12g}")
    print(f"rank(A) = {rank}")
    print(f"cond(A) = {condition:.9f}")
    print("NumPy:", reference)

    errors = []
    for pivoting in (False, True):
        print(f"\nPivoting: {pivoting}")
        x, swaps = gauss_solve(A, b, pivoting=pivoting, return_swaps=True)
        error = np.linalg.norm(np.asarray(x) - reference, ord=np.inf)
        errors.append(error)
        print("x =", x)
        print("Перестановок:", swaps)
        print("Совпадает с NumPy:", np.allclose(x, reference))
        print(f"Ошибка относительно NumPy (норма бесконечность): {error:.3e}")

    summary.append((name, all(comparisons), determinant, condition, *errors))

print("\n| Система | Диагональное преобладание | det(A) | cond(A) | Ошибка без pivoting | Ошибка с pivoting |")
print("| --- | --- | ---: | ---: | ---: | ---: |")
for name, dominates, determinant, condition, error_plain, error_pivot in summary:
    print(f"| {name} | {dominates} | {determinant:.12g} | {condition:.9f} | "
          f"{error_plain:.3e} | {error_pivot:.3e} |")

# Вывод
# Строгое диагональное преобладание обеспечивает устойчивость метода Гаусса
# без pivoting, и в системе A оба варианта прошли без перестановок.
# В системе B деление на a11 = 1 даёт множители 2 и 12, которые могут усиливать ошибки округления.
# Частичный pivoting меняет строки 1 и 3 местами и снижает множители до 1/6 и 1/12,
# при этом в данном запуске оба варианта совпали с NumPy с точностью до округления.
# Число обусловленности в 2-норме у обеих матриц равно примерно 1.899,
# поскольку матрицы отличаются только перестановкой столбцов.