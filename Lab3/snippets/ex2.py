# Convert to permutation matrix
P = np.zeros((n, n), dtype=float)
    
for i, new_pos in enumerate(sigma):
    P[new_pos, i] = 1.0

print(f"Permutation matrix")
print(P)

L_permuted = P @ L @ P.T
print(f"L (permuted)")
print(L_permuted)

