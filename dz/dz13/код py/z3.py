from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


# 1. Синтетические данные
rng = np.random.default_rng(5)
n = 100
x1 = rng.uniform(0, 5, n)
x2 = rng.uniform(0, 5, n)
beta_true = np.array([4.0, 2.0, 3.0])
y_true = 2 * x1 + 3 * x2 + 4
y = y_true + rng.normal(0, 1, n)

# 2–3. Нормальные уравнения и проверка прямым методом МНК
X = np.column_stack([np.ones(n), x1, x2])
beta = np.linalg.solve(X.T @ X, X.T @ y)
beta_numpy = np.linalg.lstsq(X, y, rcond=None)[0]
print(f"МНК и lstsq совпали: {np.allclose(beta, beta_numpy)}")

# 4. Таблица коэффициентов и абсолютных ошибок
print(f"\n{'Коэффициент':<12} {'МНК':>9} {'NumPy':>9} {'Истина':>9} {'Ошибка':>9}")
for name, estimate, check, truth in zip(("β₀", "β₁", "β₂"), beta, beta_numpy, beta_true):
    print(f"{name:<12} {estimate:9.4f} {check:9.4f} {truth:9.4f} {abs(estimate - truth):9.4f}")

# 5. Прогноз, остатки и метрики по формулам из лекции
y_pred = X @ beta
residuals = y - y_pred
ss_res = np.sum(residuals ** 2)
ss_tot = np.sum((y - y.mean()) ** 2)
r2 = 1 - ss_res / ss_tot
rmse = np.sqrt(ss_res / n)
print(f"\nR² = {r2:.4f}")
print(f"RMSE = {rmse:.4f}")

# 6–7. Наблюдения против прогнозов и график остатков
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))
limits = [min(y.min(), y_pred.min()) - 1, max(y.max(), y_pred.max()) + 1]

axes[0].scatter(y_pred, y, color="steelblue", alpha=0.75, label="Наблюдения")
axes[0].plot(limits, limits, "k--", label="Идеальное совпадение")
axes[0].set(xlim=limits, ylim=limits, aspect="equal",
            xlabel="Прогноз ŷ", ylabel="Наблюдение y", title="Наблюдения и прогнозы")
axes[0].legend()

axes[1].scatter(y_pred, residuals, color="crimson", alpha=0.7)
axes[1].axhline(0, color="black", linewidth=1, linestyle="--")
axes[1].set(xlabel="Прогноз ŷ", ylabel="Остаток y − ŷ", title="График остатков")

for ax in axes:
    ax.grid(True, alpha=0.3)
fig.tight_layout()
screens_dir = Path(__file__).resolve().parents[1] / 'screens'
screens_dir.mkdir(exist_ok=True)
plt.savefig(screens_dir / 'z3-grafiki.png', dpi=160)
plt.close()

# Вывод
# При добавлении второго фактора в матрице X появляется столбец x2.
# МНК по-прежнему минимизирует сумму квадратов остатков, поэтому
# нормальные уравнения X.T @ X @ beta = X.T @ y сохраняют тот же вид.
# Столбец единиц позволяет оценить свободный член: без него модель
# давала бы нулевой прогноз при x1 = x2 = 0.
# Коэффициенты совпали с результатом np.linalg.lstsq и отличаются
# от истинных менее чем на 0.09.
# Качество подгонки: R² = 0.9712, RMSE = 0.9454.
