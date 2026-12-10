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
