# Домашнее задание: 15 задач на отработку темы «NumPy: массивы, формы, типы данных и базовые операции»

## Блок 1. ndarray, shape, dtype (задачи 1–4)

### Задача 1. Инвентаризация массива.
Создайте массив np.arange(60).reshape(3, 4, 5). Выведите shape, ndim, size, dtype, strides, C_CONTIGUOUS. Объясните в 2–3 предложениях, что означает каждое число в strides и почему size = 60.

```python
import numpy as np

a = np.array (np.arange(60).reshape(3,4,5))
print("shape:", a.shape)
print("ndim:", a.ndim)
print("size:", a.size)
print("dtype:", a.dtype)
print("strides:", a.strides)
print("C_CONTIGUOUS:", a.flags['C_CONTIGUOUS'])

# В strides первое число 160 байт - шаг к следуещему блоку, 
# второе 40 байт - строке, третье 8 байт - элементу

# Всего в массиве 60 элементов, 
# потому что 3 (блока) * 4 (строк) * 5 (элементов в строке) = 60
```
*Терминал:*

![z1-terminal](screens/z1-terminal.png)

[Файл.py задачи 1](<код py/z1.py>)

<br>

### Задача 2. int vs float — тихая ловушка.
Создайте a = np.array([1, 2, 3, 4]). Выполните a / 2, a // 2, a / 2.0, a.dtype, (a / 2).dtype, (a // 2).dtype. Затем создайте b = np.array([1, 2, 3], dtype=np.int8), прибавьте 127 и выведите результат и dtype. Объясните: почему a / 2 не меняет a, а b + 127 даёт странный результат, и почему NumPy не падает с ошибкой.

```python
import numpy as np

a = np.array([1, 2, 3, 4])
print("a / 2:", a / 2)
print("a // 2:", a // 2)
print("a / 2.0:", a / 2.0)

print("a.dtype:", a.dtype)
print("a / 2 dtype:", (a / 2).dtype)
print("a // 2 dtype:", (a // 2).dtype)

b = np.array([1, 2, 3], dtype=np.int8)
print("b + 127:", b + 127)
print("b + 127.dtype:", (b + 127).dtype)

# Выражение a / 2 создаёт новый массив с типом float64, 
# поэтому исходный a не меняется

# В int8 есть 2**8 = 256 комбинаций: 
# 128 для чисел от -128 до -1 и 128 для чисел от 0 до 127

# При сложении b + 127 NumPy считает в int8 без проверки переполнения: 
# после 127 отсчёт продолжается с -128, поэтому получаем [-128, -127, -126] без исключения.
```
*Терминал:*

![z2-terminal](screens/z2-terminal.png)

[Файл.py задачи 2](<код py/z2.py>)

<br>

### Задача 3. float32 vs float64 — реальная точность.
Сравните np.float32(0.1) - np.float32(0.1) не поможет; сделайте иначе: float(np.float32(0.1)) - 0.1 и float(np.float64(0.1)) - 0.1. Выведите оба числа в repr и в :.20e. Посчитайте, во сколько раз ошибка float32 больше ошибки float64. Сделайте вывод: в каких задачах численных методов float32 допустим, а в каких — нет.

```python
import numpy as np

x32 = np.float32(0.1)
print("x32.dtype:", x32.dtype)
x = float(x32)

diff32 = x - 0.1 
print("repr(diff32):", repr(diff32))
print("diff32 (.20e):", format(diff32, ".20e"))


x64 = np.float64(0.1)
print("x64.dtype:", x64.dtype)
y = float(x64)

diff64 = y - 0.1
print("repr(diff64):", repr(diff64))
print("diff64 (.20e):", format(diff64, ".20e"))

from decimal import Decimal

exact = Decimal("0.1")

error32 = abs(Decimal.from_float(x) - exact)
error64 = abs(Decimal.from_float(y) - exact)

print("Ошибка float32:", format(error32, ".20e"))
print("Ошибка float64:", format(error64, ".20e"))
print("Во сколько раз:", error32 / error64)

# Для числа 0.1 ошибка float32 примерно
# в 268 435 456 раз больше ошибки float64


# float32 подходит, когда достаточно примерно 7 значащих цифр, 
# например при обработке изображений

# float64 лучше использовать, 
# когда округление может заметно исказить результат,
# например при вычитании близких чисел 
# или решении плохо обусловленных систем уравнений
```
*Терминал:*

![z3-terminal](screens/z3-terminal.png)

[Файл.py задачи 3](<код py/z3.py>)

<br>

### Задача 4. Явный dtype при создании.
Создайте четыре массива одинакового размера (2, 3):

np.zeros с dtype=np.float64;
np.zeros с dtype=np.float32;
np.ones с dtype=np.int16;
np.full со значением 7 и dtype=np.uint8.
Выведите dtype и nbytes каждого. Посчитайте, сколько байт экономит float32 по сравнению с float64 на массиве (1000, 1000). Сделайте вывод о компромиссе «память vs точность».

```python
import numpy as np

a = np.zeros((2, 3), dtype=np.float64)
print ("a.dtype:", a.dtype)
print ("a.nbytes:", a.nbytes)

b = np.zeros((2, 3), dtype=np.float32)
print ("b.dtype:", b.dtype)
print ("b.nbytes:", b.nbytes)

c = np.ones((2, 3), dtype=np.int16)
print ("c.dtype:", c.dtype)
print ("c.nbytes:", c.nbytes)

d = np.full ((2, 3), 7, dtype=np.uint8)
print ("d.dtype:", d.dtype)
print ("d.nbytes:", d.nbytes)

print ("Экономия в байтах:", 1000 * 1000 * (a.itemsize - b.itemsize))

# float32 занимает 4 байта на элемент, а float64 - 8 байт.

# Для массива (1000, 1000) переход на float32 экономит 4 000 000 байт
# float64 хранит примерно 15-16 значащих цифр, а float32 - примерно 7.
# При переходе на float32 массив занимает вдвое меньше памяти, 
# но числа округляются сильнее.
```
*Терминал:*

![z4-terminal](screens/z4-terminal.png)

[Файл.py задачи 4](<код py/z4.py>)

<br>

## Блок 2. reshape, ravel, flatten, .T, newaxis (задачи 5–8)

### Задача 5. Цепочка reshape.
Создайте a = np.arange(24). Преобразуйте последовательно в (4, 6), (2, 3, 4), (2, 2, 6), (24,). После каждого шага выведите shape и проверьте через np.array_equal(a, текущий.ravel()), что данные не потерялись. Объясните: почему reshape обычно не копирует данные и когда он вынужден скопировать.

```python
import numpy as np

a = np.arange(24)

q = a.reshape(4, 6)
print("q.shape:", q.shape)
print("Данные совпадают:", np.array_equal(a, q.ravel()))

w = q.reshape(2, 3, 4)
print("w.shape:", w.shape)
print("Данные совпадают:", np.array_equal(a, w.ravel()))

e = w.reshape(2, 2, 6)
print("e.shape:", e.shape)
print("Данные совпадают:", np.array_equal(a, e.ravel()))

r = e.reshape(24)
print("r.shape:", r.shape)
print("Данные совпадают:", np.array_equal(a, r.ravel()))

# В этом примере reshape использует ту же память: числа лежат подряд,
# и для новой формы достаточно изменить шаги по осям (strides)

# Копия нужна, когда такими шагами нельзя прочитать 
# элементы исходного массива в порядке, который требуется для новой формы
```

*Терминал:*

![z5-terminal](screens/z5-terminal.png)

[Файл.py задачи 5](<код py/z5.py>)

<br>

### Задача 6. flatten vs ravel — копия или view.
Создайте M = np.arange(12).reshape(3, 4). Получите f = M.flatten() и r = M.ravel(). Выведите f.base is None, r.base is M (или r.base is not None). Измените f[0] = 999 и r[1] = 888 — проверьте, изменился ли M в каждом случае. Сделайте вывод: когда использовать ravel, когда flatten.

```python
import numpy as np

M = np.arange(12).reshape(3, 4)
f = M.flatten()
r = M.ravel()

print("f.base is None:", f.base is None)
print("r.base is M:", r.base is M)

f[0] = 999
print("f[0] = 999:", M)

r[1] = 888
print("r[1] = 888:", M)

# flatten() делает копию, поэтому её можно менять отдельно от матрицы

# ravel() экономит память, если возможно использовать общую память матрицы
# В этом случае изменения видны и в матрице
```
*Терминал:*

![z6-terminal](screens/z6-terminal.png)

[Файл.py задачи 6](<код py/z6.py>)

<br>


### Задача 7. newaxis, squeeze, транспонирование.
Создайте v = np.arange(5). Получите:

v[:, None] — форма?
v[None, :] — форма?
np.squeeze(v[:, None]) — форма?
np.arange(6).reshape(2, 3).T — форма и содержимое.
Для каждой операции объясните одной строкой, что произошло. Затем вычислите v[:, None] + v[None, :] — какая форма получилась и что это за матрица (подсказка: таблица умножения).

```python
import numpy as np

v = np.arange(5)
print("v[:, None]:", v[:, None].shape)
# v[:, None] добавляет ось в конце, поэтому получается столбец формы (5, 1)

print("v[None, :]:", v[None, :].shape)
# v[None, :] добавляет ось в начале — получается строка формы (1, 5)

print("np.squeeze(v[:, None]):", np.squeeze(v[:, None]).shape)
# np.squeeze(v[:, None]) убирает ось длины 1 — получается массив формы (5,)


z = np.arange(6).reshape(2, 3).T
# .T меняет строки и столбцы местами — форма (2, 3) становится (3, 2)
print("z:", z)
print("z.shape:", z.shape)

x = v[:, None] + v[None, :]
# v[:, None] + v[None, :] даёт таблицу сложения чисел от 0 до 4 формы (5, 5)
print("x:", x)
print("x.shape:", x.shape)
```
*Терминал:*

![z7-terminal](screens/z7-terminal.png)

[Файл.py задачи 7](<код py/z7.py>)

<br>

### Задача 8. Транспонирование без копии.
Создайте A = np.arange(6).reshape(2, 3). Получите B = A.T. Проверьте B.base is A (или B.base is not None). Измените B[0, 1] = 999 — изменился ли A? Сделайте вывод: почему .T — view, а не копия, и как это связано с strides.

```python
import numpy as np

A = np.arange(6).reshape(2, 3)
B = A.T

print("A:", A)
print("B:", B)

print("B.base is A:", B.base is A)

B[0, 1] = 999

print("A after B:", A)

print("A.strides:", A.strides)
print("B.strides:", B.strides)

# .T меняет строки и столбцы местами, 
# поэтому шаги в памяти (strides) тоже меняются местами

# A и B используют одну и ту же память
# Запись 999 в B[0, 1], появляется в A[1, 0].
```

*Терминал:*

![z8-terminal](screens/z8-terminal.png)

[Файл.py задачи 8](<код py/z8.py>)

<br>

## Блок 3. Операции, агрегации, axis (задачи 9–11)

### Задача 9. Поэлементно vs матричное.
Создайте A = np.arange(6).reshape(2, 3) и B = np.arange(6).reshape(3, 2). Выполните A @ B, A.T @ B.T, A * A. Выведите формы и значения. Объясните: почему A * B даёт ошибку (или работает?) и в чём разница между * и @. Приведите пример, когда * и @ дают одинаковый результат (подсказка: диагональная матрица).

```python
import numpy as np

A = np.arange(6).reshape(2, 3)
B = np.arange(6).reshape(3, 2)

print("A @ B:", A @ B)
print("A @ B.shape:", (A @ B).shape)

print("A.T @ B.T:", A.T @ B.T)
print("A.T @ B.T.shape:", (A.T @ B.T).shape)

print("A * A:", A * A)
print("A * A.shape:", (A * A).shape)



# print("A * B:", A * B) ->
# ошибка ValueError: operands could not be broadcast 
# together with shapes (2,3) (3,2) 
# A * B даёт ошибку, потому что у A три столбца, а у B два
# Для поэлементного умножения эти размеры должны совпадать
# или у одной из матриц должен быть один столбец



# * умножает элементы по позициям
#  @ выполняет матричное умножение: 
# берёт строку первой матрицы и столбец второй, 
# перемножает соответствующие числа и складывает произведения

D = np.diag([2, 3])

print("D:", D)
print("D * D:", D * D)
print("D @ D:", D @ D)

# В обоих случаях числа на диагонали возводятся в квадрат,
# а вне диагонали остаются нули. Получается [[4, 0], [0, 9]]
```
*Терминал:*

![z9-terminal](screens/z9-terminal.png)

[Файл.py задачи 9](<код py/z9.py>)

<br>

### Задача 10. axis=0 vs axis=1.
Создайте M = np.arange(12).reshape(3, 4). Вычислите M.sum(axis=0), M.sum(axis=1), M.mean(axis=0), M.mean(axis=1), M.argmax(axis=0), M.argmax(axis=1). Для каждой операции объясните одной строкой: по какой оси «свернули» и что означает результат. Проверьте на маленьком примере, что M.sum(axis=0) — это сумма по столбцам, а не по строкам.

```python
import numpy as np

M = np.arange(12).reshape(3, 4)

print("M.sum(axis=0):", M.sum(axis=0))
# M.sum(axis=0) сворачивает строки и даёт сумму каждого столбца

print("M.sum(axis=1):", M.sum(axis=1))
# M.sum(axis=1) сворачивает столбцы и даёт сумму каждой строки

print("M.mean(axis=0):", M.mean(axis=0))
# M.mean(axis=0) сворачивает строки и даёт среднее каждого столбца

print("M.mean(axis=1):", M.mean(axis=1))
# M.mean(axis=1) сворачивает столбцы и даёт среднее каждой строки

print("M.argmax(axis=0):", M.argmax(axis=0))
# M.argmax(axis=0) сворачивает строки и даёт индекс строки 
# с максимумом в каждом столбце.

print("M.argmax(axis=1):", M.argmax(axis=1))
# M.argmax(axis=1) сворачивает столбцы и даёт индекс столбца
# с максимумом в каждой строке.

a = np.array([[1, 2], [3, 4]])
print("a.sum(axis=0):", a.sum(axis=0))
# a.sum(axis=0) складывает числа сверху вниз по столбцам: 
# [1 + 3, 2 + 4] = [4, 6].
```

*Терминал:*

![z10-terminal](screens/z10-terminal.png)

[Файл.py задачи 10](<код py/z10.py>)

<br>

### Задача 11. keepdims и broadcasting.
Создайте X = np.random.default_rng(42).normal(size=(5, 3)). Вычислите X.mean(axis=0) (форма (3,)) и X.mean(axis=0, keepdims=True) (форма (1, 3)). Выполните X - X.mean(axis=0) и X - X.mean(axis=0, keepdims=True) — обе формы должны дать (5, 3). Затем посчитайте X.std(axis=1) без keepdims и с ним, и нормируйте строки: (X - X.mean(axis=1, keepdims=True)) / X.std(axis=1, keepdims=True). Убедитесь, что средние по строкам ≈ 0, std по строкам ≈ 1. Объясните, зачем нужен keepdims.

```python
import numpy as np

X = np.random.default_rng(42).normal(size=(5, 3))

print("X.mean(axis=0):", X.mean(axis=0))
print("X.mean(axis=0).shape:", X.mean(axis=0).shape)

print("X.mean(axis=0, keepdims=True):", X.mean(axis=0, keepdims=True))
print("X.mean(axis=0, keepdims=True).shape:", X.mean(axis=0, keepdims=True).shape)

print("X - X.mean(axis=0):", X - X.mean(axis=0))
print("X - X.mean(axis=0).shape:", (X - X.mean(axis=0)).shape)

print("X - X.mean(axis=0, keepdims=True):", X - X.mean(axis=0, keepdims=True))
print("X - X.mean(axis=0, keepdims=True).shape:", (X - X.mean(axis=0, keepdims=True)).shape)

print("X.std(axis=1):", X.std(axis=1))
print("X.std(axis=1, keepdims=True):", X.std(axis=1, keepdims=True))

XX = (X - X.mean(axis=1, keepdims=True)) / X.std(axis=1, keepdims=True)

print("XX.mean(axis=1):", XX.mean(axis=1))
print("XX.std(axis=1):", XX.std(axis=1))

# keepdims=True сохраняет ось длины 1 
# Для расчётов по строкам форма меняется с (5,) на (5, 1)
# Из=за такой формы из каждой строки вычитается её среднее,
# а затем результат делится на её стандартное отклонение(std)
# После нормировки среднее каждой строки близко к 0, 
# а стандартное отклонение к 1
```
*Терминал:*

![z11-terminal](screens/z11-terminal.png)

[Файл.py задачи 11](<код py/z11.py>)

<br>

## Блок 4. Индексация, выборки, broadcasting (задачи 12–15)

### Задача 12. Срез — view, не копия.
Создайте a = np.arange(10). Получите b = a[2:5]. Измените b[0] = 999 и проверьте a. Затем повторите с c = a[2:5].copy() — изменился ли a? Объясните: почему это важно для численных методов (подсказка: если вы «обрезаете» данные для анализа и случайно меняете оригинал, что произойдёт с экспериментом?). Приведите пример, когда view — преимущество (экономия памяти), а когда — баг.

```python
import numpy as np

a = np.arange(10)
b = a[2:5]
b[0] = 999
print("a:", a)

a = np.arange(10)
c = a[2:5].copy()
c[0] = 999
print(a)  
print(c)  

# Срез b использует ту же память, что и a, поэтому b[0] = 999 меняет a[2]
# c = a[2:5].copy() создаёт отдельную копию, поэтому меняется только c
# Срез экономит память, когда нужно просто прочитать часть большого массива
# Если занулить выбросы в срезе, изменятся и исходные данные,
# поэтому повторный расчёт может дать другой результат
```

*Терминал:*

![z12-terminal](screens/z12-terminal.png)

[Файл.py задачи 12](<код py/z12.py>)

<br>

### Задача 13. Булева маска и fancy indexing.
Создайте a = np.random.default_rng(0).normal(size=20). Выполните:

a[a > 0] — сколько элементов?
a[(a > -1) & (a < 1)] — сколько?
a[[0, 5, 10, 15]] — что это за выборка?
a[np.abs(a) > 2] — выбросы.
Затем занулите все отрицательные через a[a < 0] = 0 и выведите результат. Объясните: почему a[a > 0] & (a < 1) даёт ошибку, а (a > 0) & (a < 1) — работает.

```python
import numpy as np

a = np.random.default_rng(0).normal(size=20)
print("a =", a)

print ("a[a > 0] =", a[a > 0].size) # 9 элементов больше 0
print ("a[(a > -1) & (a < 1)] =", a[(a > -1) & (a < 1)].size) # 15 элементов между -1 и 1
print ("a[[0, 5, 10, 15]] =", a[[0, 5, 10, 15]]) # Индексы элементов с шагом 5: 0, 5, 10, 15
print ("Выбросы:", a[np.abs(a) > 2]) # [-2.32503077]



 
a[a < 0] = 0
print("a занулили:", a) # 11 отриц. стали 0

# print(a[a > 0] & (a < 1)) 
# Ошибка TypeError: ufunc 'bitwise_and' not supported for the input types, 
# and the inputs could not be safely coerced to any supported types according to the casting rule ''safe''
# a[a > 0] & (a < 1) даёт TypeError
# Слева выбираются дробные числа, а справа для каждого элемента получается True или False
# Оператор & не поддерживает дробные числа

print("(a > 0) & (a < 1):", (a > 0) & (a < 1))
# работает, потому что оба сравнения дают 
# True или False, а & обЪединяет их
```

*Терминал:*

![z13-terminal](screens/z13-terminal.png)

[Файл.py задачи 13](<код py/z13.py>)

<br>


### Задача 14. Broadcasting в реальной задаче.
Создайте X = np.random.default_rng(1).normal(size=(100, 3)) (100 наблюдений, 3 признака). Нормируйте каждый столбец: вычтите среднее и разделите на std через broadcasting (без цикла). Убедитесь, что X_norm.mean(axis=0) ≈ 0 и X_norm.std(axis=0) ≈ 1. Затем посчитайте матрицу попарных евклидовых расстояний между строками: D[i, j] = ||X_norm[i] - X_norm[j]|| — через broadcasting в одну строку, без цикла. Проверьте, что D.shape = (100, 100), диагональ ≈ 0, матрица симметрична.

```python
import numpy as np

X = np.random.default_rng(1).normal(size=(100, 3))

print("Среднее:", X.mean(axis=0)) # [ 0.07489377 -0.0617363  -0.32146853]
print("Стандарт.отклонение:", X.std(axis=0)) # [0.95348791 0.88033032 0.88485686]


X_norm = (X - X.mean(axis=0)) / X.std(axis=0)
print("Нормирование:", X_norm)

print("X_norm Среднее:", X_norm.mean(axis=0))
print("X_norm Стандарт.отклонение:", X_norm.std(axis=0))

# дальше не понял 
# Затем посчитайте матрицу попарных евклидовых расстояний между строками: 
# D[i, j] = ||X_norm[i] - X_norm[j]|| — через broadcasting в одну строку, 
# без цикла. Проверьте, что D.shape = (100, 100), диагональ ≈ 0, матрица симметрична.
```
*Терминал:*

![z14-terminal](screens/z14-terminal.png)

![z14-terminal2](screens/z14-terminal2.png)

[Файл.py задачи 13](<код py/z13.py>)

<br>

### Задача 15. Полный кейс: загрузка → выборка → reshape → агрегация → нормировка.
Сгенерируйте «измерения»: rng = np.random.default_rng(42), 30 дней × 4 датчика, нормальное распределение со средним 20 и std 2, плюс один искусственный выброс (raw[7, 2] = 100).

Выполните по шагам и выведите результат каждого:

1. shape, dtype, size.
2. Найдите выбросы булевой маской: np.abs(raw - raw.mean(axis=0)) > 3 * raw.std(axis=0). Сколько их?
3. Замените выбросы на np.nan, затем на среднее по столбцу через np.nanmean и np.where.
4. Преобразуйте (30, 4) в (4, 30) через .T, затем обратно через .T — убедитесь через np.array_equal, что данные не изменились.
5. «Сплющите» в (120,) через ravel, затем восстановите (30, 4) через reshape — проверьте равенство.
6. Посчитайте средние и std по каждому датчику (axis=0).
7. Нормируйте каждый столбец через broadcasting. Убедитесь, что средние ≈ 0, std ≈ 1.

Оформите как один скрипт с print на каждом шаге. В конце — короткий вывод (3–5 предложений): какие операции потребовали copy(), где сработал broadcasting, где могла возникнуть ошибка формы.

```python
import numpy as np

rng = np.random.default_rng(42)
raw = rng.normal(loc=20, scale=2, size=(30, 4))
raw[7, 2] = 100

# 1
print("raw.shape:", raw.shape) # (30, 4)
print("raw.dtype:", raw.dtype) # float64
print("raw.size:", raw.size) # 120

# 2
bool_maska = np.abs(raw - raw.mean(axis=0)) > 3 * raw.std(axis=0)
print("Выбросы булевой маской:", bool_maska)
print("Сколько их:", bool_maska.sum()) # 1 выброс (один True)

# 3
clean = raw.copy()
clean[bool_maska] = np.nan
print("Выброс вместо 100:", clean[7, 2]) # nan

stolb_mean = np.nanmean(clean, axis=0)
print("Средние по столбцам:", stolb_mean) # [19.56359574 19.65209383 20.16983484 19.99414514]

clean = np.where(bool_maska, stolb_mean, clean)
print("Значение после замены:", clean[7, 2]) # 20.169834839931493

# 4
transponirovanie = clean.T
print("Форма после транспонирования:", transponirovanie.shape) # (4, 30)

back = transponirovanie.T
print("Форма после обратного транспонирования:", back.shape) # (30, 4)
print("Массивы совпадают:", np.array_equal(back, clean)) # True 

# 5
flat = clean.ravel()
print("Форма после ravel:", flat.shape) # (120, )

restored = flat.reshape(30, 4)
print("Форма после reshape:", restored.shape) # (30, 4)
print("Массивы совпадают:", np.array_equal(restored, clean)) # True

# 6
mean = clean.mean(axis=0)
print("Средние по датчикам:", mean) # [19.56359574 19.65209383 20.16983484 19.99414514]

std = clean.std(axis=0)
print("Стандартные отклонения по датчикам:", std) # [1.52880621 1.60600729 1.50580872 1.30311065]


# 7
Norm = (clean - mean) / std
print("Средние после нормировки:", Norm.mean(axis=0)) # [ 4.08562073e-15  5.35220016e-15 -2.22044605e-15 -3.83397018e-15]
print("Стандартные отклонения после нормировки:", Norm.std(axis=0)) # [1. 1. 1. 1.]

# Использовал raw.copy(), чтобы заменить выброс на np.nan в копии и сохранить исходный raw
# Broadcasting сработал при поиске выбросов, замене через np.where и нормировке: каждому столбцу соответствовало своё значение
# При reshape могла возникнуть ошибка, если бы в новой форме было не 120 элементов
# После нормировки средние по датчикам получились близкими к нулю, а стандартные отклонения к единице
```
*Терминал:*

![z15-terminal](screens/z15-terminal.png)

[Файл.py задачи 15](<код py/z15.py>)

<br>





