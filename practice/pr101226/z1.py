import numpy as np 
import matplotlib.pyplot as plt  

# Данные: таблица значений 
x_table = np.array([0, 1, 2, 3, 4]) 
y_table = np.array([1.000, 2.718, 7.389, 20.086, 54.598])  

print("Таблица:") 
print("x:", x_table) 
print("y:", np.round(y_table, 4))


# Линейная интерполяция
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

print("Линейная интерполяция:", linear_interp(x_table, y_table, 0.5))
print("Линейная интерполяция:", linear_interp(x_table, y_table, 1.5))
print("Линейная интерполяция:", linear_interp(x_table, y_table, 2.5))
print("Линейная интерполяция:", linear_interp(x_table, y_table, 3.5))

# Полином Лагранжа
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

print("Полином Лагранжа:", lagrange(x_table, y_table, 0.5))
print("Полином Лагранжа:", lagrange(x_table, y_table, 1.5))
print("Полином Лагранжа:", lagrange(x_table, y_table, 2.5))
print("Полином Лагранжа:", lagrange(x_table, y_table, 3.5))

print("Эталон (0.5):", np.exp(0.5))
print("Эталон (1.5):", np.exp(1.5))
print("Эталон (2.5):", np.exp(2.5))
print("Эталон (3.5):", np.exp(3.5))

print("Ошибка линейной (0.5):", abs(linear_interp(x_table, y_table, 0.5) - np.exp(0.5)))
print("Ошибка линейной (1.5):", abs(linear_interp(x_table, y_table, 1.5) - np.exp(1.5)))
print("Ошибка линейной (2.5):", abs(linear_interp(x_table, y_table, 2.5) - np.exp(2.5)))
print("Ошибка линейной (3.5):", abs(linear_interp(x_table, y_table, 3.5) - np.exp(3.5)))

print("Ошибка Лагранжа (0.5):", abs(lagrange(x_table, y_table, 0.5) - np.exp(0.5)))
print("Ошибка Лагранжа (1.5):", abs(lagrange(x_table, y_table, 1.5) - np.exp(1.5)))
print("Ошибка Лагранжа (2.5):", abs(lagrange(x_table, y_table, 2.5) - np.exp(2.5)))
print("Ошибка Лагранжа (3.5):", abs(lagrange(x_table, y_table, 3.5) - np.exp(3.5)))



# Визуализация
x_dense = np.linspace(x_table[0], x_table[-1], 300)
y_linear = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
y_lagrange = np.array([lagrange(x_table, y_table, x) for x in x_dense])

plt.figure(figsize=(10, 6))
plt.plot(x_dense, np.exp(x_dense), 'k--', lw=1, label='e^x — эталон')
plt.plot(x_dense, y_linear, 'b-', lw=2, label='линейная интерполяция')
plt.plot(x_dense, y_lagrange, 'r-', lw=1.5, label='полином Лагранжа')
plt.plot(x_table, y_table, 'ko', markersize=8, label='узлы таблицы')
plt.axhline(0, color='gray', lw=0.5)
plt.grid(True, alpha=0.3)
plt.legend()
plt.title('Интерполяция табличных данных')
plt.xlabel('x')
plt.ylabel('y')
plt.tight_layout()
plt.show()


print("Во сколько раз меньше ошибка Лагранжа (0.5):",
    abs(linear_interp(x_table, y_table, 0.5) - np.exp(0.5)) /
    abs(lagrange(x_table, y_table, 0.5) - np.exp(0.5)))

print("Во сколько раз меньше ошибка Лагранжа (1.5):",
    abs(linear_interp(x_table, y_table, 1.5) - np.exp(1.5)) /
    abs(lagrange(x_table, y_table, 1.5) - np.exp(1.5)))

print("Во сколько раз меньше ошибка Лагранжа (2.5):",
    abs(linear_interp(x_table, y_table, 2.5) - np.exp(2.5)) /
    abs(lagrange(x_table, y_table, 2.5) - np.exp(2.5)))

print("Во сколько раз меньше ошибка Лагранжа (3.5):",
    abs(linear_interp(x_table, y_table, 3.5) - np.exp(3.5)) /
    abs(lagrange(x_table, y_table, 3.5) - np.exp(3.5)))

print("Граница ошибки (0.5):", np.exp(1) / 8)
print("Граница ошибки (1.5):", np.exp(2) / 8)
print("Граница ошибки (2.5):", np.exp(3) / 8)
print("Граница ошибки (3.5):", np.exp(4) / 8)


# Вывод
# Во всех четырёх точках полином Лагранжа оказался точнее линейной интерполяции
# При x = 0.5, 1.5, 2.5 и 3.5 ошибка Лагранжа была меньше примерно в 1.15, 6.36, 14.70 и 14.21 раза
# При шаге h = 1 во всех четырёх точках ошибка линейной интерполяции оказалась меньше граници ошибки