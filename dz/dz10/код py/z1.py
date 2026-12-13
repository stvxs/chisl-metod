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


A = [[2, 4, -2], [1, 3, 1], [3, 5, -3]]
b = [2, 7, 1]
A_np = np.array(A, dtype=float)
b_np = np.array(b, dtype=float)

print_augmented(A, b, "1. Расширенная матрица")
print("\n2. Проверка матрицы")
print(f"det(A) = {np.linalg.det(A_np):.12g}")
print(f"rank(A) = {np.linalg.matrix_rank(A_np)}")
print(f"cond(A) = {np.linalg.cond(A_np):.9f}")

print("\n3. Метод Гаусса без pivoting")
x_plain, swaps_plain = gauss_solve(A, b, pivoting=False, return_swaps=True)

print("\n4. Метод Гаусса с частичным pivoting")
x_pivot, swaps_pivot = gauss_solve(A, b, return_swaps=True)

print("\n5. Сравнение решений")
x_np = np.linalg.solve(A_np, b_np)
print("NumPy:", x_np)
print("Оба варианта совпадают:", np.allclose(x_plain, x_pivot))
print("| Вариант | Решение | Совпадает с NumPy | Перестановки |")
print("| --- | --- | --- | --- |")
results = (
    ("Без pivoting", x_plain, swaps_plain),
    ("С pivoting", x_pivot, swaps_pivot),
)
for name, x, swaps in results:
    solution = ", ".join(f"{value:.12g}" for value in x)
    matches = "Да" if np.allclose(x, x_np) else "Нет"
    print(f"| {name} | ({solution}) | {matches} | {swaps} |")

print("\n6. Подстановка в исходные уравнения")
for name, x, _ in results:
    lhs = A_np @ x
    print(name)
    for i, (row, actual, expected) in enumerate(zip(A, lhs, b), start=1):
        terms = " + ".join(f"({a})·({v:.12g})" for a, v in zip(row, x))
        print(f"Уравнение {i}: {terms} = {actual:.12g} (ожидается {expected})")
    print(f"Максимальная абсолютная невязка: {np.max(np.abs(lhs - b_np)):.3e}")

# Вывод
# На первом шаге строки 1 и 3 меняются местами, потому что |a31| = 3 - максимум в первом столбце.
# При делении на a11 = 2 максимальный модуль множителя исключения равен 3/2,
# а при выборе a31 = 3 он равен 2/3.
# В этой задаче оба варианта дали решение (-1, 2, 2), совпадающее с ответом NumPy.