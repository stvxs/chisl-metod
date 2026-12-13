# 10 задач на тему «Переписать обработку большого массива с циклов на NumPy; сравнить время и читаемость»

## Блок 1. Основные операции (задачи 1–4)

### Задача 1. Сумма массива. Сравните:

цикл for x in a: s += x;
a.sum().
Запустите compare на n = 10^5, 10^6, 10^7. Постройте таблицу «n → ускорение». Оцените, как ускорение зависит от n и почему. В выводе ответьте: при каком n разница становится заметной (>10×)?

```python
import time # Модуль для замера времени
import numpy as np

rng = np.random.default_rng(42) # Любой seed (42) - начальное число генератора, 
                                # чтобы при повторном запуске получить те же массивы


def loop_sum(arr): # Подсчёт суммы циклом
    total = 0.0 # Начальное значение суммы
    for x in arr: # Перебор элементов массива
        total += x # Прибавление очередного элемента
    return total # Возврат суммы

def numpy_sum(arr): # Подсчёт суммы через NumPy
    return arr.sum() # Сумма всех элементов массива

def measure(fn, arr, repeat=3): # Замер времени функции, по умолчанию три раза
    best = float("inf") # Начальное значение для поиска минимума
    result = None # Начальное значение до первого запуска
    for _ in range(repeat): # Повторение замера
        t0 = time.perf_counter() # Время перед вызовом функции
        result = fn(arr) # Вызов функции на массиве
        t1 = time.perf_counter() # Время после вызова функции
        best = min(best, t1 - t0) # Сохранение самого короткого времени
    return result, best # Результат последнего запуска и минимальное время



for n in (10**5, 10**6, 10**7): # Проверка трёх размеров за один запуск циклом
    a = rng.normal(size=n) # Создание одного массива из n чисел для обоих способов
    print("n:", n) # Вывод размера массива
    r_loop,  t_loop  = measure(loop_sum,  a) # Сумма и время для цикла
    r_numpy, t_numpy = measure(numpy_sum, a) # Сумма и время для NumPy

    print(f"цикл:   {t_loop*1000:10.2f} мс   результат = {r_loop:.6f}") # Вывод времени цикла в мс и суммы
    print(f"NumPy:  {t_numpy*1000:10.2f} мс   результат = {r_numpy:.6f}") # Вывод времени NumPy в мс и суммы
    print(f"ускорение: {t_loop / t_numpy:.1f}×") # Отношение времени цикла ко времени NumPy
    print(f"результаты совпадают: {np.isclose(r_loop, r_numpy)}") # Проверка совпадения сумм с учётом погрешности

    print(n, "|", round(t_loop / t_numpy, 1)) # Вывод размера и ускорения для таблицы
    
    # Таблица из данных термиминала:
    #    n     | ускорение
    #------------------
    # 100000   | 271.4
    # 1000000  | 197.8
    # 10000000 | 144.3

# Суммы совпали для всех трёх размеров, а ускорение NumPy снижалось с 271.4x -> 197.8x -> 144.3x
# Причина - большой массив хуже помещается в кеш, и на чтение данных уходит больше времени
# NumPy быстрее в (271.4x) раз чем в 10 раз уже при n = 100 000, наименьшем из проверенных размеров
```
*Терминал:*

![z1-terminal](screens/z1-terminal.png)

[Файл.py задачи 1](<код py/z1.py>)

<br>

### Задача 2. Среднее и стандартное отклонение. Реализуйте среднее и std:

«в лоб»: цикл с суммой и суммой квадратов, потом формула;
NumPy: a.mean(), a.std().
Сравните на n = 10^6. Проверьте, совпадают ли результаты до 1e-12.

```python
import time
from math import sqrt
import numpy as np


rng = np.random.default_rng(42)
n = 10**6
a = rng.normal(size=n)


def loop_mean_std(a):
    total = 0.0
    total_sq = 0.0

    for x in a:
        total += x
        total_sq += x * x

    mean = total / a.size
    variance = total_sq / a.size - mean**2
    return mean, sqrt(variance)


def numpy_mean_std(a):
    return a.mean(), a.std()


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


(mean_loop, std_loop), t_loop = measure(loop_mean_std, a)
(mean_numpy, std_numpy), t_numpy = measure(numpy_mean_std, a)

print(f"цикл:      {t_loop * 1000:10.2f} мс")
print(f"NumPy:     {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")

tol = 1e-12
mean_diff = abs(mean_loop - mean_numpy)
std_diff = abs(std_loop - std_numpy)

print(f"среднее: цикл = {mean_loop:.15f}, NumPy = {mean_numpy:.15f}")
print(f"std:     цикл = {std_loop:.15f}, NumPy = {std_numpy:.15f}")
print(f"разница для среднего: {mean_diff:.3e}, совпадает: {mean_diff <= tol}")
print(f"разница для std:      {std_diff:.3e}, совпадает: {std_diff <= tol}")

# NumPy вычисляет среднее и стандартное отклонение быстрее цикла
# Результаты обоих способов совпадают с точностью до 1e-12
```

*Терминал:*

![z2-terminal](screens/z2-terminal.png)

[Файл.py задачи 2](<код py/z2.py>)

<br>

### Задача 3. Поэлементное преобразование: (y = \sin(x) + x^2). Реализуйте:

цикл с math.sin(x) + x*x;
NumPy: np.sin(a) + a**2.
Сравните на n = 10^6.

```python
import math
import time
import numpy as np


rng = np.random.default_rng(42)
a = rng.normal(size=10**6)


def loop_transform(a):
    result = [0.0] * a.size
    for i, x in enumerate(a):
        result[i] = math.sin(x) + x * x
    return result


def numpy_transform(a):
    return np.sin(a) + a**2


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


r_loop, t_loop = measure(loop_transform, a)
r_numpy, t_numpy = measure(numpy_transform, a)

print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")

# На 1 000 000 элементов NumPy выполнил преобразование в 15.1 раза быстрее цикла
# Результаты обоих способов совпали с учётом погрешности округления
```

*Терминал:*

![z3-terminal](screens/z3-terminal.png)

[Файл.py задачи 3](<код py/z3.py>)

<br>



### Задача 4. Условная замена (clipping). Замените все значения < 0 на 0, все > 1 на 1:

«в лоб»: цикл с if/elif;
NumPy: np.clip(a, 0, 1).
Сравните на n = 10^6. Посчитайте, сколько элементов было изменено (np.sum((a < 0) | (a > 1))) — это полезная побочная статистика.

```python
import time
import numpy as np

rng = np.random.default_rng(42)
a = rng.normal(size=10**6)

def loop_clip(a):
    result = [0.0] * a.size

    for i, x in enumerate(a):
        if x < 0:
            result[i] = 0.0
        elif x > 1:
            result[i] = 1.0
        else:
            result[i] = x

    return result


def numpy_clip(a):
    return np.clip(a, 0, 1)


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


r_loop, t_loop = measure(loop_clip, a)
r_numpy, t_numpy = measure(numpy_clip, a)
changed = np.sum((a < 0) | (a > 1))

print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.array_equal(r_loop, r_numpy)}")
print(f"изменено элементов: {changed} из {a.size}")

# На 1 000 000 элементов NumPy выполнил замену в 57.1 раза быстрее цикла
# Результаты обоих способов совпали. Изменено 658924 элементов
```
*Терминал:*

![z4-terminal](screens/z4-terminal.png)

[Файл.py задачи 4](<код py/z4.py>)

<br>


## Блок 2. Агрегации по осям (задачи 5–7)

### Задача 5. Сумма по строкам матрицы. Дан массив matrix формы (n, 10), n = 10^5:

цикл: for i in range(n): s = 0; for j in range(10): s += m[i, j]; result[i] = s;
NumPy: m.sum(axis=1).
Сравните время и SLOC.

```python
import time
import numpy as np


rng = np.random.default_rng(42)
matrix = rng.normal(size=(100_000, 10))


def loop_sum_rows(mat):
    result = [0.0] * mat.shape[0]
    for i in range(mat.shape[0]):
        s = 0.0
        for j in range(mat.shape[1]):
            s += mat[i, j]
        result[i] = s
    return result


def numpy_sum_rows(mat):
    return mat.sum(axis=1)


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


r_loop, t_loop = measure(loop_sum_rows, matrix)
r_numpy, t_numpy = measure(numpy_sum_rows, matrix)

print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")
print("SLOC: цикл - 8 строк, NumPy - 2 строки")

# На 100 000 строк NumPy вычислил суммы в 119.3 раза быстрее цикла
# Функция NumPy занимает 2 строки, а функция с циклом - 8
```

*Терминал:*

![z5-terminal](screens/z5-terminal.png)

[Файл.py задачи 5](<код py/z5.py>)

<br>


### Задача 6. Среднее по столбцам и нормировка. Дан matrix формы (n, 10):

цикл: для каждого столбца вычислить среднее, потом вычесть;
NumPy: m - m.mean(axis=0) (broadcasting).

```python
import time
import numpy as np


rng = np.random.default_rng(42)
matrix = rng.normal(size=(100_000, 10))


def loop_center_columns(mat):
    n_rows, n_cols = mat.shape
    result = np.empty_like(mat)

    for j in range(n_cols):
        total = 0.0
        for i in range(n_rows):
            total += mat[i, j]

        mean = total / n_rows
        for i in range(n_rows):
            result[i, j] = mat[i, j] - mean

    return result


def numpy_center_columns(mat):
    return mat - mat.mean(axis=0)


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


r_loop, t_loop = measure(loop_center_columns, matrix)
r_numpy, t_numpy = measure(numpy_center_columns, matrix)

print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.allclose(r_loop, r_numpy)}")
print(f"средние по столбцам близки к нулю: {np.allclose(r_numpy.mean(axis=0), 0)}")

# NumPy вычел средние по столбцам в 89.5 раза быстрее цикла
# Результаты совпали, средние по столбцам после вычитания близки к нулю
```

*Терминал:*

![z6-terminal](screens/z6-terminal.png)

[Файл.py задачи 6](<код py/z6.py>)

<br>


### Сравните. Задача 7. Поиск максимума и его индекса. Дан a длины 10^6:

цикл: пройти, запомнить max_val и max_idx;
NumPy: a.max(), a.argmax().
Сравните.

```python
import time
import numpy as np


rng = np.random.default_rng(42)
a = rng.normal(size=10**6)


def loop_max_and_index(a):
    max_val = a[0]
    max_idx = 0

    for i in range(1, a.size):
        x = a[i]
        if x > max_val:
            max_val = x
            max_idx = i

    return max_val, max_idx


def numpy_max_and_index(a):
    return a.max(), a.argmax()


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


r_loop, t_loop = measure(loop_max_and_index, a)
r_numpy, t_numpy = measure(numpy_max_and_index, a)

max_val, max_idx = r_numpy
print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"максимум: {max_val:.6f}, индекс: {max_idx}")
print(f"максимум и индекс совпадают: {r_loop == r_numpy}")

# На 1 000 000 элементов NumPy нашёл максимум и его индекс в 163.6 раза быстрее цикла
# Максимальное значение и его индекс совпали в обоих способах
```

*Терминал:*

![z7-terminal](screens/z7-terminal.png)

[Файл.py задачи 7](<код py/z7.py>)

<br>

## Блок 3. Фильтрация и маски (задачи 8–10)

### Задача 8. Фильтрация по порогу. Дан a длины 10^6:

цикл: [x for x in a if x > 0] (список Python);
NumPy: a[a > 0].
Сравните время и память.

```python
import sys
import time
import numpy as np


rng = np.random.default_rng(42)
a = rng.normal(size=10**6)


def loop_filter(a):
    return [x for x in a if x > 0]


def numpy_filter(a):
    return a[a > 0]


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


r_loop, t_loop = measure(loop_filter, a)
r_numpy, t_numpy = measure(numpy_filter, a)

memory_loop = sys.getsizeof(r_loop) + sum(sys.getsizeof(x) for x in r_loop)
memory_numpy = sys.getsizeof(r_numpy)
mib = 1024**2

print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")

print(f"память списка: {memory_loop / mib:.2f} МиБ")
print(f"память массива: {memory_numpy / mib:.2f} МиБ")
print(f"отношение размеров: {memory_loop / memory_numpy:.1f}×")

print(f"отобрано элементов: {r_numpy.size} из {a.size}")
print(f"результаты совпадают: {np.array_equal(r_loop, r_numpy)}")

# На 1 000 000 элементов NumPy выполнил фильтрацию в 13.2 раза быстрее
# Список занял в 5 раза больше памяти, чем массив NumPy
# Оба способа отобрали одинаковые значения в одинаковом порядке
```

*Терминал:*

![z8-terminal](screens/z8-terminal.png)

[Файл.py задачи 8](<код py/z8.py>)

<br>


### Задача 9. Замена по маске (in-place). Дан a длины 10^6. Замените все отрицательные на их модуль:

цикл: for i in range(n): if a[i] < 0: a[i] = -a[i];
NumPy: a[a < 0] *= -1 (или np.abs(a, out=a)).
Сравните.

```python
import time
import numpy as np


rng = np.random.default_rng(42)
a = rng.normal(size=10**6)


def loop_replace(a):
    for i in range(a.size):
        if a[i] < 0:
            a[i] = -a[i]


def numpy_replace(a):
    a[a < 0] *= -1


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None

    for _ in range(repeat):
        result = x.copy()

        t0 = time.perf_counter()
        fn(result)
        t1 = time.perf_counter()

        best = min(best, t1 - t0)

    return result, best


r_loop, t_loop = measure(loop_replace, a)
r_numpy, t_numpy = measure(numpy_replace, a)

print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.array_equal(r_loop, r_numpy)}")

# На массиве из 1 000 000 элементов NumPy выполнил замену в 12.6 раза быстрее цикла
# Оба способа дали одинаковые результаты
```
*Терминал:*

![z9-terminal](screens/z9-terminal.png)

[Файл.py задачи 9](<код py/z9.py>)

<br>


### Задача 10. Комбинированная маска. Дан a длины 10^6. Выберите элементы, для которых (a > -1) & (a < 1):

цикл: if -1 < x < 1;
NumPy: a[(a > -1) & (a < 1)].
Сравните. Обратите внимание: в Python условие -1 < x < 1 — читаемое, а в NumPy нужно (a > -1) & (a < 1) — скобки обязательны, иначе ValueError/неверный результат.

```python
import time
import numpy as np


rng = np.random.default_rng(42)
a = rng.normal(size=10**6)


def loop_replace(a):
    for i in range(a.size):
        if a[i] < 0:
            a[i] = -a[i]


def numpy_replace(a):
    a[a < 0] *= -1


def measure(fn, x, repeat=3):
    best = float("inf")
    result = None

    for _ in range(repeat):
        result = x.copy()

        t0 = time.perf_counter()
        fn(result)
        t1 = time.perf_counter()

        best = min(best, t1 - t0)

    return result, best


r_loop, t_loop = measure(loop_replace, a)
r_numpy, t_numpy = measure(numpy_replace, a)

print(f"цикл:   {t_loop * 1000:10.2f} мс")
print(f"NumPy:  {t_numpy * 1000:10.2f} мс")
print(f"ускорение: {t_loop / t_numpy:.1f}×")
print(f"результаты совпадают: {np.array_equal(r_loop, r_numpy)}")

# На массиве из 1 000 000 элементов NumPy выполнил замену в 12.6 раза быстрее цикла
# Оба способа дали одинаковые результаты
```

*Терминал:*

![z10-terminal](screens/z10-terminal.png)

[Файл.py задачи 10](<код py/z10.py>)

<br>






