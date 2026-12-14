import math

a = 1 + 10**(-8)
b = 1

f = a - b
print("f:", f)

# производная по a (b - const) -> 1 - 0 = 1
df_a = 1

# производная по b (a - const) -> 0 - 1 = -1
df_b = -1

# cond = abs(x * df / f) ->
cond_a = abs(a * df_a / f)
cond_b = abs(b * df_b / f)

print("cond_a:", cond_a)
print("cond_b:", cond_b)

# cond_a/b > 100000000 -> очень большая из-за маленькой разности a - b


# изменение a + da
da = 10**(-9)
a2 = a + da

# новое значение ф
f2 = a2 - b
print("f2:", f2)

# изменение ф
df = f2 - f

# отношение изменений 
ratio = df / da
print("ratio:", ratio)
# примерно 1 значит абслоютная погрешность не усиливется 

relative_a = da / a
relative_f = df / f
print("relative_a:", relative_a)
# изменение a очень маленькое
print("relative_f:", relative_f)
# изменение ф есть 0.10 = 10% 
    

relative_ratio = abs(relative_f / relative_a)
print("relative_ratio:", relative_ratio)
# относительная погрешность увеличилась в 100 млн раз

# Вывод:
# при вычитании близких чисел будет плохая обусловленность
# т.к. разность чисел очень маленькая, а cond получается очень большим
# абсолютная погрешность в таких числах минимальная, но
# относительная погрешность будет усиливаться безумно сильно
# экспериментальное значение relative_ratio 
# практически совпадает с cond_a
