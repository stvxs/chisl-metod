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




