def ks_distance(x, kmin, gamma):
    tail = x[x >= kmin]
    k, S = ccdf(tail)
    P = zeta(gamma, k) / zeta(gamma, kmin)
    return np.max(np.abs(S - P))


gamma_hat, _ = mle_gamma(syn, 1)
print("D = {:.4f}".format(ks_distance(syn, 1, gamma_hat)))
