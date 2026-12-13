# Exercise 8
# The iteration converges only if alpha < 1 / spectral radius of A

spectral_radius = max(abs(np.linalg.eigvals(A)))
print("Spectral radius: {:.4f}, so alpha must be < {:.4f}".format(spectral_radius, 1 / spectral_radius))

for alpha in [0.001, 0.01, 0.1, 0.5, 0.75, 1]:
    kc = katz_centrality(A, alpha=alpha)
    print("alpha = {}: {}".format(alpha, kc.ravel()))
