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

