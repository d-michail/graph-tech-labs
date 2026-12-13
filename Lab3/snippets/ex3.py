eigenvalues, eigenvectors = sla.eigsh(L_permuted, k=3, which='SM', mode='normal')

print(eigenvalues)
print(eigenvectors)

