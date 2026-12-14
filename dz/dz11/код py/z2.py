from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000, verbose=False):
    """Метод Якоби из лекции. Возвращает (x, journal, status)."""
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)

    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)

    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули — метод Якоби неприменим")

    journal = []
    prev_residual = None

    for k in range(1, max_iter + 1):
        x_new = (b - A @ x + diag * x) / diag

        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)

        journal.append({"iter": k, "residual": residual, "step": step})

        if verbose:
            print(f"iter {k:3d}: residual = {residual:.3e}, step = {step:.3e}")

        if prev_residual is not None and residual > 1e6 * prev_residual:
            return x_new, journal, "diverged"
        prev_residual = residual

        if step < eps or residual < eps:
            return x_new, journal, "ok"

        x = x_new

    return x, journal, "max_iter"


A = np.array([
    [1, 2, -3, 1],
    [4, -1, 1, 2],
    [2, 3, 1, -1],
    [1, -2, 3, 5],
], dtype=float)
b = np.array([5, 0, 10, 3], dtype=float)
order = [1, 0, 3, 2]
A_permuted = A[order]
b_permuted = b[order]
eps = 1e-10
max_iter = 500


def check_dominance(matrix, label):
    print(f"\n{label}")
    print("Строка | Диагональ | Сумма остальных | Строгое преобладание")
    for i, row in enumerate(matrix):
        diag = abs(row[i])
        off = np.sum(np.abs(row)) - diag
        print(f"{i + 1} | {diag:.0f} | {off:.0f} | {'да' if diag > off else 'нет'}")

    B = np.eye(len(matrix)) - matrix / np.diag(matrix)[:, None]
    print(f"Спектральный радиус: {max(abs(np.linalg.eigvals(B))):.8f}")


check_dominance(A, "Исходная система")
check_dominance(A_permuted, "Переставленная система")
x0 = np.zeros(4)
_, original_log, original_status = jacobi(A, b, x0, eps, max_iter)
_, permuted_log, permuted_status = jacobi(A_permuted, b_permuted, x0, eps, max_iter)

print("\nСистема | Итерации | Статус | Конечная невязка")
for label, journal, status in (
    ("Исходная", original_log, original_status),
    ("Переставленная", permuted_log, permuted_status),
):
    print(f"{label} | {len(journal)} | {status} | {journal[-1]['residual']:.8e}")

print("\nx0 | Итерации | Статус | Конечная невязка")
for label, start in (
    ("Нули", x0),
    ("Единицы", np.ones(4)),
    ("Случайный", np.random.default_rng(0).normal(size=4)),
):
    _, journal, status = jacobi(A_permuted, b_permuted, start, eps, max_iter)
    print(f"{label} | {len(journal)} | {status} | {journal[-1]['residual']:.8e}")

fig, axes = plt.subplots(1, 2, figsize=(12, 4.5), sharey=True)
for ax, title, journal, color in (
    (axes[0], "Исходная система", original_log, "tab:blue"),
    (axes[1], "После перестановки строк", permuted_log, "tab:orange"),
):
    finite_rows = [row for row in journal if np.isfinite(row["residual"])]
    ax.semilogy([row["iter"] for row in finite_rows],
                [row["residual"] for row in finite_rows], color=color)
    ax.set(xlabel="Итерация", title=title)
    ax.grid(alpha=0.25)

axes[0].set_ylabel("Евклидова норма невязки")
fig.tight_layout()
script_dir = Path(__file__).resolve().parent
assignment_dir = script_dir.parent if script_dir.name == "код py" else script_dir
screens_dir = assignment_dir / "screens"
screens_dir.mkdir(exist_ok=True)
fig.savefig(screens_dir / "z2-grafiki.png", dpi=180)
plt.close(fig)

# После перестановки строк строгого диагонального преобладания по-прежнему нет.
# Спектральный радиус снизился с 4.3702 до 2.2152 и остался больше единицы.
# Поэтому в этих запусках невязка росла до переполнения, а метод завершился
# со статусом diverged. Перестановка замедлила рост невязки.
# После перестановки все три старта дали расходимость на 443-444-й итерации.
# Начальное приближение меняет начальную ошибку, а сходимость из любого
# старта гарантируется, когда спектральный радиус меньше единицы.

