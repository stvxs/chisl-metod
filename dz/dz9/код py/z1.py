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
