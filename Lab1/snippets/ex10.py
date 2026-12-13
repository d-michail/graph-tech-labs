# Exercise 10

x = np.ones((n, 1)) / n

for _ in range(100):
    x_old = x
    x = P_T @ x
    if np.linalg.norm(x - x_old) < 0.00001:
        break

print(x)
