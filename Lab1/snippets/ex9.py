# Exercise 9

A = nx.to_numpy_array(ya_dg)
n = A.shape[0]

P = A.copy()

for row in range(n):
    if np.all(P[row, :] == 0):
        # dangling vertex: jump uniformly at random
        P[row, :] = 1 / n
    else:
        d = (P[row, :] == 1).sum()
        P[row, :] = P[row, :] / d

alpha = 0.85
P = alpha * P + (1 - alpha) / n

print("P")
print(P)

P_T = np.transpose(P)
print("P^Τ")
print(P_T)
