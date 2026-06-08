a = b = c = d = f = 42
c = 43
print(a, b, c, d, f)

x, y, z = 1, 2, 3
print(x, y, z)

data = 1, 2, 3
x, y, z = data
print(x, y, z)

data = [1, 2, 3, 4]
w, x, y, z = data
print(w, x, y, z)

data.append(5)
w, x, y, z,a = data
print(w, x, y, z, a)
