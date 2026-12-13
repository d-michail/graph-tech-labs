def mle_gamma(x, kmin):
    x = x[x >= kmin]
    n = len(x)
    # minimize -ln L(gamma)
    res = minimize_scalar(lambda gm: -log_likelihood(gm, x, kmin), bounds=(1.01, 6), method="bounded")
    gamma = res.x
    sigma = (gamma - 1) / np.sqrt(n)
    return gamma, sigma


def mle_gamma_approx(x, kmin):
    x = x[x >= kmin]
    n = len(x)
    gamma = 1 + n / np.sum(np.log(x / (kmin - 0.5)))
    sigma = (gamma - 1) / np.sqrt(n)
    return gamma, sigma


print("Exact MLE:  gamma = {:.3f} +- {:.3f}".format(*mle_gamma(syn, 1)))
print("Approx MLE: gamma = {:.3f} +- {:.3f}".format(*mle_gamma_approx(syn, 1)))

for kmin in [1, 3, 6, 10]:
    print(
        "kmin = {:2d}: exact {:.3f}, approx {:.3f}".format(
            kmin, mle_gamma(syn, kmin)[0], mle_gamma_approx(syn, kmin)[0]
        )
    )
