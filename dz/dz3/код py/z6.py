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
