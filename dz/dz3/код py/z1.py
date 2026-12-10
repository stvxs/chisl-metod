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

