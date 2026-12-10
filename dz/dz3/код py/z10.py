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