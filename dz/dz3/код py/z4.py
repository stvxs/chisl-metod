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



