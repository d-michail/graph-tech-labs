def fit_power_law(x, min_tail=50):
    kmins, gammas, Ds = [], [], []
    for kmin in np.unique(x)[:-1]:
        if np.sum(x >= kmin) < min_tail:
            break
        gamma, _ = mle_gamma(x, kmin)
        kmins.append(kmin)
        gammas.append(gamma)
        Ds.append(ks_distance(x, kmin, gamma))

    best = int(np.argmin(Ds))
    kmin = kmins[best]
    gamma, sigma = mle_gamma(x, kmin)
    return {
        "kmin": kmin,
        "gamma": gamma,
        "sigma": sigma,
        "D": Ds[best],
        "n_tail": int(np.sum(x >= kmin)),
        "kmins": np.array(kmins),
        "gammas": np.array(gammas),
        "Ds": np.array(Ds),
    }


fit2 = fit_power_law(syn2)
print(
    "kmin = {}, gamma = {:.3f} +- {:.3f}, D = {:.4f}, tail = {} values".format(
        fit2["kmin"], fit2["gamma"], fit2["sigma"], fit2["D"], fit2["n_tail"]
    )
)
