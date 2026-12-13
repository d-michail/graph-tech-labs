# Exercise 12

# authority scores: eigenvector of A^T A for the largest (in absolute value) eigenvalue
x = power_method(A_T_A)
print("Authorities")
print(x)

# hub scores
y = A @ x
y = y / np.linalg.norm(y)
print("Hubs")
print(y)

# Compare with NetworkX (it normalizes so that the scores sum to 1)
hubs, authorities = nx.hits(hits_graph)
print("NetworkX authorities: {}".format(authorities))
print("NetworkX hubs: {}".format(hubs))
