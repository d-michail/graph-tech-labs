
A = nx.adjacency_matrix(G)
D = np.diag(np.sum(A.toarray(), axis=1))
    
# Compute Laplacian
L = D - A.toarray()

print(L)

