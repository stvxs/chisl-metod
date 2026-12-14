# Т. Пифагора 
import math
a = 3
b = 4 
c = math.sqrt(a**2 + b**2)

print(c)
# на обычных числах работает нормально

# a = 10**(200)
# b = 10**(200)
# c = math.sqrt(a**2 + b**2)
# print(c)
# Ошибка: OverflowError: int too large to convert to float

a = 10.0**(200)
b = 10.0**(200)
c = math.sqrt(a * a + b * b)
print(c)
# происходит переполнение -> inf

a = 10.0**(-200)
b = 10.0**(-200)
c = math.sqrt(a * a + b * b)

print(c)
