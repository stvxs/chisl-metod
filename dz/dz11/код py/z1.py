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


def solve_poisson(n, eps, max_iter):
    h = 1 / (n + 1)
    nodes = np.arange(1, n + 1) * h
    A = (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)) / h**2
    b = np.ones(n)

    print(f"\nn = {n}, h = {h:.8f}")
    rows, cols = np.indices(A.shape)
    print(f"Трёхдиагональная: {np.all(A[np.abs(rows - cols) > 1] == 0)}")
    for i in range(n):
        diag = abs(A[i, i])
        off = np.sum(np.abs(A[i])) - diag
        relation = ">" if diag > off else "=" if diag == off else "<"
        print(f"Строка {i + 1:2d}: {diag:.0f} {relation} {off:.0f}")

    u, journal, status = jacobi(A, b, eps=eps, max_iter=max_iter)
    exact = nodes * (1 - nodes) / 2
    error = np.max(np.abs(u - exact))
    rho = np.cos(np.pi / (n + 1))
    return nodes, u, journal, status, error, rho


results = {}
for n in (20, 50):
    results[n] = solve_poisson(n, eps=1e-8, max_iter=20000)

fig, (solution_ax, history_ax) = plt.subplots(1, 2, figsize=(12, 4.5))
curve_nodes = np.linspace(0, 1, 400)
solution_ax.plot(curve_nodes, curve_nodes * (1 - curve_nodes) / 2,
                 color="black", label="Точное решение")

print("\nn | Итерации | Статус | Макс. ошибка | Невязка | Шаг | ρ")
for (n, result), color, marker in zip(
    results.items(), ("tab:blue", "tab:orange"), ("o", "x")
):
    nodes, u, journal, status, error, rho = result
    last = journal[-1]
    print(f"{n} | {len(journal)} | {status} | {error:.8e} | "
          f"{last['residual']:.8e} | {last['step']:.8e} | {rho:.8f}")

    solution_ax.plot(nodes, u, linestyle="none", marker=marker,
                     markersize=4, color=color, label=f"Якоби, n={n}")
    iterations = [row["iter"] for row in journal]
    history_ax.semilogy(iterations, [row["residual"] for row in journal],
                        color=color, label=f"Невязка, n={n}")
    history_ax.semilogy(iterations, [row["step"] for row in journal],
                        "--", color=color, label=f"Шаг, n={n}")

solution_ax.set(xlabel="x", ylabel="u(x)", title="Решение в узлах")
history_ax.set(xlabel="Итерация", ylabel="Евклидова норма",
               title="Невязка и шаг")
for ax in (solution_ax, history_ax):
    ax.grid(alpha=0.25)
    ax.legend()

fig.tight_layout()
script_dir = Path(__file__).resolve().parent
assignment_dir = script_dir.parent if script_dir.name == "код py" else script_dir
screens_dir = assignment_dir / "screens"
screens_dir.mkdir(exist_ok=True)
fig.savefig(screens_dir / "z1-grafiki.png", dpi=180)
plt.close(fig)

# Обе матрицы трёхдиагональные. На крайних строках диагональное
# преобладание строгое, а во внутренних строках выполняется равенство.
# В обоих случаях сработал критерий остановки по шагу меньше 1e-8.
# При увеличении n с 20 до 50 число итераций выросло с 1164 до 6177
# (примерно в 5,3 раза). Спектральный радиус приблизился к единице,
# поэтому на более мелкой сетке метод Якоби сходится медленнее.

