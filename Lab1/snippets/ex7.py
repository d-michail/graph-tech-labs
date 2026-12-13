# Katz centrality

def katz_centrality(A, alpha, max_iterations=100, eps=0.00001):
    n = A.shape[0]

    # x_k set to [[0] [0] ... [0]]
    x_k = np.zeros((n, 1))

    # beta set to [[1] [1] ... [1]]
    beta = np.ones((n, 1))

    # A transpose
    A_T = np.transpose(A)

    l2_norm = eps
    while max_iterations > 0 and l2_norm >= eps:
        x_k_old = x_k

        x_k = alpha * A_T @ x_k + beta

        l2_norm = np.linalg.norm(x_k_old - x_k)
        max_iterations -= 1

    return x_k


kc = katz_centrality(A, alpha=0.5)
print(kc)
