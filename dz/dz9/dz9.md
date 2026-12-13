# Домашнее задание Метод Ньютона и метод секущих
Что должно быть в коде:
функции 
newton , 
secant (можно взять из лекции);
журнал итераций для каждого метода;
вывод таблицы: метод → корень → число итераций.

## Задача 1. Найти корень полинома тремя методами
Условие. Дана функция f(x) = x³ − 2x − 5.
1. Локализуйте корень: постройте график на [−1, 3] или проверьте смену знака f(2) и
f(3).
2. Найдите корень тремя методами с точностью ε = 10−10:
бисекция на найденном интервале;
Ньютон (f′(x) = 3x² − 2), старт — левая граница интервала;
секущие, две точки — левая и правая границы интервала.
3. Выведите журнал для Ньютона и для секущих.
4. Постройте таблицу:
Метод Корень Итераций
Бисекция
Секущие
Ньютон
Вывод: во сколько раз Ньютон быстрее бисекции? Совпадают ли корни до 10−10?

```python
def newton(f, df, x0, eps=1e-12, max_iter=100):
    journal = []
    x = x0
    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            return x, journal, "zero_derivative"
        x_new = x - fx / dfx
        journal.append({
            "iter": k,
            "x": x,
            "f(x)": fx,
            "f'(x)": dfx,
            "x_new": x_new,
            "step": abs(x_new - x),
        })
        if abs(x_new - x) < eps or abs(fx) < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"


def secant(f, x0, x1, eps=1e-12, max_iter=100):
    journal = []
    x_prev, x_curr = x0, x1
    f_prev, f_curr = f(x_prev), f(x_curr)
    for k in range(1, max_iter + 1):
        if f_curr - f_prev == 0:
            return x_curr, journal, "zero_denominator"
        x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        journal.append({
            "iter": k,
            "x_prev": x_prev,
            "x_curr": x_curr,
            "f_curr": f_curr,
            "x_new": x_new,
            "step": abs(x_new - x_curr),
        })
        if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
            return x_new, journal, "ok"
        x_prev, f_prev = x_curr, f_curr
        x_curr = x_new
        f_curr = f(x_curr)
    return x_curr, journal, "max_iter"


def bisection(f, a, b, eps=1e-12, max_iter=200):
    journal = []
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Нет смены знака")
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        journal.append({"iter": k, "a": a, "b": b, "c": c, "f(c)": fc})
        if fc == 0 or (b - a) < eps:
            return c, journal, "ok"
        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc
    return c, journal, "max_iter"


def f(x):
    return x**3 - 2*x - 5


def df(x):
    return 3*x**2 - 2


a, b = 2, 3
eps = 1e-10
print(f"f({a}) = {f(a)}, f({b}) = {f(b)}")

runs = (
    ("Бисекция", bisection(f, a, b, eps)),
    ("Ньютон", newton(f, df, a, eps)),
    ("Секущие", secant(f, a, b, eps)),
)
for name, (root, journal, status) in runs:
    print()
    print(name)
    for row in journal:
        print(row)
    print(f"Корень {root:.15f}. Итераций {len(journal)}. Статус {status}.")

# Вывод
# Метод Ньютона сошёлся за 5 итераций, а бисекция - за 35
# Методу Ньютона потребовалось в 7 раз меньше итераций
# Наибольшее расхождение между приближениями около 2.62e-11
# Следовательно, корни совпадают с точностью до 1e-10
```

| Метод | Корень | Итераций |
| --- | ---: | ---: |
| Бисекция | 2.094551481568487 | 35 |
| Секущие | 2.094551481542327 | 7 |
| Ньютон | 2.094551481542327 | 5 |

*Терминал:*

![z1-terminal](screens/z1-terminal.png)

![z1-terminal2](screens/z1-terminal2.png)

[Файл.py задачи 1](<код py/z1.py>)

<br>


## Задача 2. Сравнить на функции с плохим стартом
Условие. Дана функция f(x) = x³ − 2x + 2. У неё один действительный корень (около
−1.769).
1. Постройте график на [−3, 3]. Убедитесь, что корень один.
2. Запустите Ньютона с x₀ = 0. Выведите журнал. Что происходит с f′(xk) и с шагом?
3. Запустите Ньютона с x₀ = −2. Сколько итераций?
4. Запустите секущие с x₀ = −2, x₁ = −1. Сколько итераций?
5. Запустите бисекцию на [−2, −1]. Сколько итераций?
6. Постройте таблицу:
Метод Старт Корень Итераций
Ньютон
Ньютон
Секущие
0
−2
…
…
…
−2, −1
Бисекция
[−2, −1]
…
…
…
…
…
Вывод: почему Ньютон с x₀ = 0 не сходится? Связано ли это с f′(xk)?

```python
from pathlib import Path

import matplotlib.pyplot as plt


def newton(f, df, x0, eps=1e-12, max_iter=100):
    journal = []
    x = x0
    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            return x, journal, "zero_derivative"
        x_new = x - fx / dfx
        journal.append({
            "iter": k,
            "x": x,
            "f(x)": fx,
            "f'(x)": dfx,
            "x_new": x_new,
            "step": abs(x_new - x),
        })
        if abs(x_new - x) < eps or abs(fx) < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"


def secant(f, x0, x1, eps=1e-12, max_iter=100):
    journal = []
    x_prev, x_curr = x0, x1
    f_prev, f_curr = f(x_prev), f(x_curr)
    for k in range(1, max_iter + 1):
        if f_curr - f_prev == 0:
            return x_curr, journal, "zero_denominator"
        x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        journal.append({
            "iter": k,
            "x_prev": x_prev,
            "x_curr": x_curr,
            "f_curr": f_curr,
            "x_new": x_new,
            "step": abs(x_new - x_curr),
        })
        if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
            return x_new, journal, "ok"
        x_prev, f_prev = x_curr, f_curr
        x_curr = x_new
        f_curr = f(x_curr)
    return x_curr, journal, "max_iter"


def bisection(f, a, b, eps=1e-12, max_iter=200):
    journal = []
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Нет смены знака")
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        journal.append({"iter": k, "a": a, "b": b, "c": c, "f(c)": fc})
        if fc == 0 or (b - a) < eps:
            return c, journal, "ok"
        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc
    return c, journal, "max_iter"


def f(x):
    return x**3 - 2*x + 2


def df(x):
    return 3*x**2 - 2


eps = 1e-10
runs = (
    ("Ньютон, x0 = 0", newton(f, df, 0, eps)),
    ("Ньютон, x0 = -2", newton(f, df, -2, eps)),
    ("Секущие, x0 = -2, x1 = -1", secant(f, -2, -1, eps)),
    ("Бисекция, [-2, -1]", bisection(f, -2, -1, eps)),
)
for name, (root, journal, status) in runs:
    print()
    print(name)
    for row in journal:
        print(row)
    if status == "ok":
        print(f"Корень {root:.15f}. Итераций {len(journal)}. Статус {status}.")
    else:
        print(f"Корень не найден. Итераций {len(journal)}. Статус {status}.")

# График на [-3, 3].
x_values = [-3 + i / 50 for i in range(301)]
y_values = [f(x) for x in x_values]

plt.figure(figsize=(8, 4))
plt.plot(x_values, y_values)
plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)
plt.xlim(-3, 3)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("f(x) = x³ − 2x + 2")
plt.grid(alpha=0.3)
plt.tight_layout()
screens = Path(__file__).resolve().parent.parent / "screens"
screens.mkdir(exist_ok=True)
plt.savefig(screens / "z2-grafik.png", dpi=150)
plt.close()


# Вывод
# При x0 = 0 метод Ньютона попадает в цикл 0 -> 1 -> 0
# и останавливается после 100 итераций по лимиту.
# Производная чередуется между -2 и 1, поэтому каждый шаг можно вычислить.
# Модуль шага остаётся равным 1, а значения функции чередуются между 2 и 1.
# При старте с -2 Ньютон находит корень за 5 итераций.
# Метод секущих сходится за 8 итераций, бисекция - за 35.
```

| Метод | Старт | Корень | Итераций |
| --- | --- | ---: | ---: |
| Ньютон | 0 | Не найден | 100 (лимит) |
| Ньютон | −2 | -1.769292354238631 | 5 |
| Секущие | −2, −1 | -1.769292354238631 | 8 |
| Бисекция | [−2, −1] | -1.769292354263598 | 35 |


*График:*

![z2-grafik](screens/z2-grafik.png)

*Терминал:*

![z2-terminal](screens/z2-terminal.png)

![z2-terminal2](screens/z2-terminal2.png)

![z2-terminal3](screens/z2-terminal3.png)

![z2-terminal4](screens/z2-terminal4.png)

[Файл .py задачи 2](<код py/z2.py>)

<br>


## Задача 3. Уравнение с параметром
Условие. Дано уравнение f(x) = cos x − kx = 0, где k > 0.
1. Для k = 0.5 локализуйте корень на [0, 2] и найдите его тремя методами
(бисекция, Ньютон, секущие) с ε = 10−10. f′(x) = −sin x − k.
2. Для k = 1, 2, 5 повторите только методом Ньютона. Постройте таблицу:
k Корень Итераций Ньютона
0.5
1
2
5
3. Для k = 0.5 прогоните метод Ньютона с ε = 10−4, 10−8, 10−12. Постройте таблицу:
ε
1e−4
1e−8
1e−12
Итераций
Фактическая ошибка

Вывод: как параметр k и точность ε влияют на число итераций? Совпадает ли рост
числа итераций с теоретической оценкой (квадратичная сходимость — примерно +1
итерация на каждые два знака точности)

```python
from decimal import Decimal
from math import cos, sin


def newton(f, df, x0, eps=1e-12, max_iter=100):
    journal = []
    x = x0
    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            return x, journal, "zero_derivative"
        x_new = x - fx / dfx
        journal.append({
            "iter": k,
            "x": x,
            "f(x)": fx,
            "f'(x)": dfx,
            "x_new": x_new,
            "step": abs(x_new - x),
        })
        if abs(x_new - x) < eps or abs(fx) < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"


def secant(f, x0, x1, eps=1e-12, max_iter=100):
    journal = []
    x_prev, x_curr = x0, x1
    f_prev, f_curr = f(x_prev), f(x_curr)
    for k in range(1, max_iter + 1):
        if f_curr - f_prev == 0:
            return x_curr, journal, "zero_denominator"
        x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        journal.append({
            "iter": k,
            "x_prev": x_prev,
            "x_curr": x_curr,
            "f_curr": f_curr,
            "x_new": x_new,
            "step": abs(x_new - x_curr),
        })
        if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
            return x_new, journal, "ok"
        x_prev, f_prev = x_curr, f_curr
        x_curr = x_new
        f_curr = f(x_curr)
    return x_curr, journal, "max_iter"


def bisection(f, a, b, eps=1e-12, max_iter=200):
    journal = []
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Нет смены знака")
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        journal.append({"iter": k, "a": a, "b": b, "c": c, "f(c)": fc})
        if fc == 0 or (b - a) < eps:
            return c, journal, "ok"
        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc
    return c, journal, "max_iter"


# Эталон для k = 0.5, вычисленный с повышенной точностью.
reference = Decimal("1.02986652932225882760211851687382463515291919169810")
a, b = 0, 2
eps = 1e-10

print("1. Три метода при k = 0.5")
k = 0.5
f = lambda x: cos(x) - k*x
df = lambda x: -sin(x) - k
print(f"f(0) = {f(a):.15f}, f(2) = {f(b):.15f}")
runs = (
    ("Бисекция", bisection(f, a, b, eps)),
    ("Ньютон", newton(f, df, a, eps)),
    ("Секущие", secant(f, a, b, eps)),
)
for name, (root, journal, status) in runs:
    print(name)
    for row in journal:
        print(row)
    print(f"Корень {root:.15f}. Итераций {len(journal)}. Статус {status}.")

print("\n2. Метод Ньютона при k = 1, 2, 5")
for k in (1, 2, 5):
    root, journal, status = newton(f, df, a, eps)
    print(f"k = {k}")
    for row in journal:
        print(row)
    print(f"Корень {root:.15f}. Итераций {len(journal)}. Статус {status}.")

print("\n3. Влияние точности при k = 0.5")
k = 0.5
for eps in (1e-4, 1e-8, 1e-12):
    root, journal, status = newton(f, df, a, eps)
    error = abs(Decimal.from_float(root) - reference)
    print(f"eps = {eps:.0e}")
    for row in journal:
        print(row)
    print(f"Корень {root:.15f}. Итераций {len(journal)}. Статус {status}.")
    print(f"Фактическая ошибка {error:.6e}.")

# Вывод
# При увеличении k от 0.5 до 5 корень приближается к нулю,
# а число итераций Ньютона при старте с x0 = 0 снижается с 6 до 4.
# При eps = 1e-4, 1e-8 и 1e-12 потребовалось 5, 6 и 6 итераций.
# Уже пятая итерация дала итоговое приближение во всех трёх запусках.
# При более строгих допусках критерий остановки сработал на шестой итерации.
# Правило «+1 итерация на каждые два знака» здесь не выполняется.
# При квадратичной сходимости число верных цифр вблизи корня
# примерно удваивается за шаг, пока позволяет точность вычислений.
```

### 2. Влияние параметра k на метод Ньютона

| k | Корень | Итераций Ньютона |
| ---: | ---: | ---: |
| 0.5 | 1.029866529322259 | 6 |
| 1 | 0.739085133215161 | 6 |
| 2 | 0.450183611294874 | 5 |
| 5 | 0.196164281187842 | 4 |

### 3. Влияние точности при k = 0.5

| ε | Итераций | Фактическая ошибка |
| ---: | ---: | ---: |
| 1e-4 | 5 | 3.365438e-17 |
| 1e-8 | 6 | 3.365438e-17 |
| 1e-12 | 6 | 3.365438e-17 |

*Терминал:*

![z3-terminal](screens/z3-terminal.png)

![z3-terminal2](screens/z3-terminal2.png)

![z3-terminal3](screens/z3-terminal3.png)

[Файл .py задачи 3](<код py/z3.py>)

<br>

