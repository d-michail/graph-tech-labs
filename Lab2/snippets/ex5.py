def mle_gamma(x, kmin):
    x = x[x >= kmin]
    n = len(x)
    gamma = 1 + n / np.sum(np.log(x / (kmin - 0.5)))
    sigma = (gamma - 1) / np.sqrt(n)
    return gamma, sigma


gamma, sigma = mle_gamma(syn, 10)
print("gamma = {:.3f} +- {:.3f}".format(gamma, sigma))
