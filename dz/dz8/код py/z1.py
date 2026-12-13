import math

def bisection(f, a, b, eps=1e-9, max_iter=200):
    """
    Метод половинного деления с журналом итераций.
    
    Возвращает: (корень, журнал, статус)
      статус = 'ok'        — достигнута точность по длине интервала
      статус = 'f_zero'    — f(c) == 0 (точное попадание)
      статус = 'max_iter'  — исчерпан лимит итераций
    """
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError(
            f"Нет смены знака на [{a}, {b}]: f(a)={fa}, f(b)={fb}"
        )
    
    journal = []   # список словарей - каждая запись = одна итерация
    
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        length = b - a
        
        # записываем всё, что нужно для аудита
        journal.append({
            "iter": k,
            "a": a,
            "b": b,
            "c": c,
            "f(c)": fc,
            "length": length,
        })
        
        # условия остановки
        if fc == 0:
            return c, journal, "f_zero"
        if length < eps:
            return c, journal, "ok"
        
        # обновляем интервал
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc
    
    return c, journal, "max_iter"
def print_journal(journal, title=""):
    if title:
        print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'a':>12} | {'b':>12} | {'c':>12} | "
          f"{'f(c)':>14} | {'b-a':>10}")
    print("-" * 80)
    for row in journal:
        print(f"{row['iter']:>3} | {row['a']:>12.6f} | {row['b']:>12.6f} | "
              f"{row['c']:>12.6f} | {row['f(c)']:>14.3e} | "
              f"{row['length']:>10.2e}")


# Функция для задачи 1
def f(x):
    return x**3 - 2*x - 5


# Локализация: f(2) = -1, f(3) = 16 -> корень на [2, 3]
print(f"f(2) = {f(2)}, f(3) = {f(3)}")
root, journal, status = bisection(f, 2, 3, eps=1e-6)
print_journal(journal, "f(x) = x³ − 2x − 5,  [2, 3]")
print(f"корень: {root:.12f},  f(root) = {f(root):.3e},  статус: {status}")
print(f"итераций: {len(journal)}")

# Вывод
# Методом бисекции найден корень x +-= 2.094551563263
# Проверка подстановкой дала |f(x)| +-= 9.121e-7 < 1e-6
# Длина интервала впервые стала меньше 1e-6 на 21-й итерации журнала и составила 9.54e-7
# Это согласуется с оценкой log₂(1 / 1e-6) +-= 19.93: нужно 20 делений,
# а первая строка журнала показывает интервал до первого деления
