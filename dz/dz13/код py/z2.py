from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


# 1. Синтетические данные. В rng.normal параметр scale задаёт σ.
rng = np.random.default_rng(4)
n = 50
x = rng.uniform(-3, 3, n)
y_true = x ** 3 - 2 * x ** 2 + x + 5
y = y_true + rng.normal(0, 2.0, n)

# 2–3. Подгонка и метрики по формулам из лекции
ss_tot = np.sum((y - y.mean()) ** 2)
coefficients = {}
predictions = {}
residuals = {}

print(f"{'Степень':>7} {'R²':>9} {'RMSE':>9}  Совпадает с истиной?")
for degree in range(1, 6):
    coef = np.polyfit(x, y, deg=degree)
    y_pred = np.polyval(coef, x)
    errors = y - y_pred
    ss_res = np.sum(errors ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / n)

    coefficients[degree] = coef
    predictions[degree] = y_pred
    residuals[degree] = errors
    truth = "x³ − 2x² + x + 5 (по степени)" if degree == 3 else "—"
    print(f"{degree:7d} {r2:9.4f} {rmse:9.4f}  {truth}")

print("\nКоэффициенты от старшей степени к свободному члену")
for degree in (3, 5):
    print(f"Степень {degree}: {np.round(coefficients[degree], 4)}")
    print(f"Прогноз при x = 4: {np.polyval(coefficients[degree], 4):.4f}")
print(f"Истинное значение при x = 4: {4 ** 3 - 2 * 4 ** 2 + 4 + 5}")

# 4–5. Полиномы и остатки для степеней 1, 3 и 5
fig, grid = plt.subplots(2, 2, figsize=(12, 8))
axes = grid.ravel()
x_line = np.linspace(-3, 3, 300)
axes[0].scatter(x, y, color="black", alpha=0.55, s=18, label="Наблюдения")
for degree, coef in coefficients.items():
    axes[0].plot(x_line, np.polyval(coef, x_line), label=f"Степень {degree}")
axes[0].set(xlabel="x", ylabel="y", title="Полиномы степеней 1–5")
axes[0].legend()

limit = 1.12 * max(np.max(np.abs(residuals[d])) for d in (1, 3, 5))
prediction_min = min(np.min(predictions[d]) for d in (1, 3, 5))
prediction_max = max(np.max(predictions[d]) for d in (1, 3, 5))
for ax, degree in zip(axes[1:], (1, 3, 5)):
    ax.scatter(predictions[degree], residuals[degree], color="steelblue", alpha=0.8)
    ax.axhline(0, color="black", linewidth=1, linestyle="--")
    ax.set(xlabel="Прогноз ŷ", ylabel="Остаток y − ŷ",
           title=f"Остатки, степень {degree}",
           xlim=(prediction_min - 2, prediction_max + 2), ylim=(-limit, limit))

for ax in axes:
    ax.grid(True, alpha=0.3)
fig.tight_layout()
screens_dir = Path(__file__).resolve().parents[1] / 'screens'
screens_dir.mkdir(exist_ok=True)
plt.savefig(screens_dir / 'z2-grafiki.png', dpi=160)
plt.close()

# Вывод
# Для этих данных достаточно полинома степени 3: у линейной модели
# в остатках видна систематика, а у кубической явной структуры нет.
# При переходе от степени 3 к 5 обучающий RMSE снижается
# с 2.0507 до 2.0466, а R² почти не меняется.
# Дополнительные члены могут подгонять шум, поэтому переобучение
# проверяют по ошибке на новых данных.
# При x = 4 полином степени 5 даёт 45.7112 при истинном значении 41.
# В этой точке экстраполяции кубическая модель ошибается меньше.