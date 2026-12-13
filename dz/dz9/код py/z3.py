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
