# 1.1.
import math

x = 10**(-8)
f = math.sqrt(x)
# производная ф корня x = 1 / (2 * корень x)
# значит df = 1 / (2 * math.sqrt(x))
df = 1 / (2 * math.sqrt(x))
# cond = abs(x * df / f)
cond = abs(x * df / f)
print("1.1:", cond)
# обусловленность = 0,5 -> хорошая

# 1.2.
import math

x = 1.001
f = math.log(x)
# произдная ф ln x = 1 / x
df = 1 / x
cond = abs(x * df / f)
print("1.2:", cond)
# обусловленность > 1000 -> плохая

# 1.3.
import math

x = 1.000001
f = x - 1
df = 1
cond = abs(x * df / f)
print("1.3:", cond)
# обусловленность > 1000000 -> очень плохая

# 1.4.
import math

x = math.pi / 2
f = math.sin(x)
df = math.cos(x)
cond = abs(x * df / f)
print("1.4:", cond)
# примерно 9.6 на 10 в -17 т.е. очень маленькое число 
# 0.000000... -> очень хорошая обусловленность

# Вывод: 4 -> 1 -> 2 -> 3 по возрастанию обусловленности
# самая опасная это 3 т.к. при маленьких изменениях x, 
# f изменяется очень сильно  


