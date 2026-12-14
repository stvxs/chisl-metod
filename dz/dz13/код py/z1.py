from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


# 1. Синтетические измерения с двумя уровнями шума
rng = np.random.default_rng(3)
n = 25
n1 = 10
n2 = n - n1
sigma1, sigma2 = 0.5, 3.0
x = rng.uniform(0, 10, n)
y_true = 4 * x - 1
noise1 = rng.normal(0, sigma1, n1)
noise2 = rng.normal(0, sigma2, n2)
y = y_true + np.concatenate([noise1, noise2])
sigma = np.repeat([sigma1, sigma2], [n1, n2])
w = 1 / sigma ** 2


# 2. Обычный МНК. Функция из лекции
def least_squares_linear(x, y):
    """
    Возвращает (a, b) для модели y = a*x + b по формулам нормальных уравнений.
    """
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b


# 3. Взвешенный МНК по формулам из задания
def least_squares_weighted(x, y, w):
    sum_w = np.sum(w)
    sum_wx = np.sum(w * x)
    sum_wy = np.sum(w * y)
    sum_wxx = np.sum(w * x * x)
    sum_wxy = np.sum(w * x * y)
    a = (sum_w * sum_wxy - sum_wx * sum_wy) / (sum_w * sum_wxx - sum_wx ** 2)
    b = (sum_wy - a * sum_wx) / sum_w
    return a, b


a, b = least_squares_linear(x, y)
a_w, b_w = least_squares_weighted(x, y, w)

# polyfit взвешивает остаток до возведения в квадрат
coef = np.polyfit(x, y, deg=1)
coef_w = np.polyfit(x, y, deg=1, w=np.sqrt(w))
print(f"NumPy, обычный МНК: a = {coef[0]:.4f}, b = {coef[1]:.4f}")
print(f"NumPy, взвешенный МНК: a = {coef_w[0]:.4f}, b = {coef_w[1]:.4f}")
print(f"Обычный МНК совпал: {np.allclose([a, b], coef)}")
print(f"Взвешенный МНК совпал: {np.allclose([a_w, b_w], coef_w)}")

# 4. Прогноз, остатки и одинаковые невзвешенные метрики для двух моделей
y_pred = a * x + b
y_pred_w = a_w * x + b_w
residuals = y - y_pred
residuals_w = y - y_pred_w
ss_tot = np.sum((y - y.mean()) ** 2)
ss_res = np.sum(residuals ** 2)
ss_res_w = np.sum(residuals_w ** 2)
r2 = 1 - ss_res / ss_tot
r2_w = 1 - ss_res_w / ss_tot
rmse = np.sqrt(ss_res / n)
rmse_w = np.sqrt(ss_res_w / n)

print(f"\n{'Метод':<20} {'a':>9} {'b':>9} {'R²':>9} {'RMSE':>9}")
print(f"{'Обычный МНК':<20} {a:9.4f} {b:9.4f} {r2:9.4f} {rmse:9.4f}")
print(f"{'Взвешенный МНК':<20} {a_w:9.4f} {b_w:9.4f} {r2_w:9.4f} {rmse_w:9.4f}")
print(f"{'Истина':<20} {4.0:9.4f} {-1.0:9.4f} {'—':>9} {'—':>9}")

print(f"\n{'Метод':<20} {'|a − 4|':>9} {'|b + 1|':>9} {'SD, σ=0.5':>12} {'SD, σ=3':>12}")
for name, slope, intercept, errors in [
    ("Обычный МНК", a, b, residuals),
    ("Взвешенный МНК", a_w, b_w, residuals_w),
]:
    print(
        f"{name:<20} {abs(slope - 4):9.4f} {abs(intercept + 1):9.4f} "
        f"{np.std(errors[:n1]):12.4f} {np.std(errors[n1:]):12.4f}"
    )

# 5–6. Прямые и остатки. У графиков остатков одинаковые шкалы.
fig, axes = plt.subplots(1, 3, figsize=(15, 4.6))
groups = [
    (slice(0, n1), "o", "steelblue", "σ = 0.5"),
    (slice(n1, n), "^", "darkorange", "σ = 3.0"),
]
x_line = np.linspace(0, 10, 200)

for group, marker, color, label in groups:
    axes[0].scatter(x[group], y[group], marker=marker, color=color, label=label)
axes[0].plot(x_line, 4 * x_line - 1, "k--", label="Истинная прямая")
axes[0].plot(x_line, a * x_line + b, color="teal", label="Обычный МНК")
axes[0].plot(x_line, a_w * x_line + b_w, ":", color="crimson", linewidth=2.5,
             label="Взвешенный МНК")
axes[0].set(xlabel="x", ylabel="y", title="Аппроксимация")
axes[0].legend()

limit = 1.1 * max(np.max(np.abs(residuals)), np.max(np.abs(residuals_w)))
for ax, title, prediction, errors in [
    (axes[1], "Остатки обычного МНК", y_pred, residuals),
    (axes[2], "Остатки взвешенного МНК", y_pred_w, residuals_w),
]:
    for group, marker, color, label in groups:
        ax.scatter(prediction[group], errors[group], marker=marker, color=color, label=label)
    ax.axhline(0, color="black", linewidth=1, linestyle="--")
    ax.set(xlabel="Прогноз ŷ", ylabel="Остаток y − ŷ", title=title,
           xlim=(-2, 41), ylim=(-limit, limit))
    ax.legend()

for ax in axes:
    ax.grid(True, alpha=0.3)
fig.tight_layout()
screens_dir = Path(__file__).resolve().parents[1] / 'screens'
screens_dir.mkdir(exist_ok=True)
plt.savefig(screens_dir / 'z1-grafiki.png', dpi=160)
plt.close()

# Вывод
# В этой выборке обычный МНК дал оба коэффициента ближе к истинным.
# У обоих методов разброс остатков больше в группе с σ = 3.
# Взвешенный МНК учитывает точность измерений: при весах 1/σ² точка
# с σ = 0.5 получает в 36 раз больший вес, чем точка с σ = 3.
# Такой выбор весов предполагает, что при заданных x ошибки
# некоррелированы, имеют нулевое среднее и известные дисперсии.