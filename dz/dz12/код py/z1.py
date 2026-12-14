import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Табличные значения из условия
x_table = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
y_table = np.array([1.000, 1.649, 2.718, 4.482, 7.389, 12.182, 20.086])


def linear_interp(x_nodes, y_nodes, x):
    """
    Кусочно-линейная интерполяция.
    Ищет отрезок [x_i, x_{i+1}], содержащий x, и вычисляет y на прямой.
    """
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона [{x_nodes[0]}, {x_nodes[-1]}]")


def lagrange(x_nodes, y_nodes, x):
    """
    Интерполяционный полином Лагранжа.
    Суммирует y_i * L_i(x), где L_i(x) = prod_{j != i} (x - x_j)/(x_i - x_j).
    """
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result


x_test = np.array([0.25, 0.75, 1.25, 1.75, 2.25, 2.75])
print(f"{'x':>6} | {'exp(x)':>10} | {'Линейная':>10} | "
      f"{'Ошибка лин.':>12} | {'Лагранж':>10} | {'Ошибка Лагр.':>12}")
print("-" * 75)
for x in x_test:
    true_val = np.exp(x)
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    err_lin = abs(lin - true_val)
    err_lag = abs(lag - true_val)
    print(f"{x:>6.2f} | {true_val:>10.6f} | {lin:>10.6f} | "
          f"{err_lin:>12.6f} | {lag:>10.6f} | {err_lag:>12.6f}")

x_dense = np.linspace(x_table[0], x_table[-1], 300)
y_linear = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
y_lagrange = np.array([lagrange(x_table, y_table, x) for x in x_dense])

plt.figure(figsize=(10, 6))
plt.plot(x_dense, y_linear, 'b-', lw=2, label='линейная интерполяция')
plt.plot(x_dense, y_lagrange, 'r-', lw=1.5, label='полином Лагранжа')
plt.plot(x_dense, np.exp(x_dense), 'k--', lw=1, label='exp(x) — эталон')
plt.plot(x_table, y_table, 'ko', markersize=8, label='узлы таблицы')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title('Интерполяция табличных значений экспоненты')
plt.xlabel('x')
plt.ylabel('y')
plt.tight_layout()
screens_dir = Path(__file__).resolve().parents[1] / 'screens'
screens_dir.mkdir(exist_ok=True)
plt.savefig(screens_dir / 'z1-grafik.png', dpi=160)
plt.close()

# Вывод
# Во всех шести точках полином Лагранжа дал меньшую абсолютную ошибку.
# В зависимости от точки его ошибка оказалась примерно в 99–2152 раза меньше.
# При h = 0.5 теоретическая верхняя граница ошибки линейной интерполяции
# для точных узлов равна e**3 * h**2 / 8 ≈ 0.627673. С учётом округления
# табличных значений граница составляет около 0.628173.
# Все наблюдаемые ошибки укладываются в эту границу. Для проверки порядка
# O(h**2) нужны расчёты при нескольких шагах.



