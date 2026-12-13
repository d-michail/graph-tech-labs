def bootstrap_pvalue(x, fit, B=100, seed=0):
    rng = np.random.default_rng(seed)
    n = len(x)
    body = x[x < fit["kmin"]]
    q_tail = fit["n_tail"] / n

    count = 0
    for _ in range(B):
        from_tail = rng.random(n) < q_tail
        n_tail = from_tail.sum()
        sample = np.empty(n, dtype=int)
        sample[from_tail] = sample_power_law(n_tail, fit["gamma"], fit["kmin"], rng)
        sample[~from_tail] = rng.choice(body, n - n_tail)
        if fit_power_law(sample)["D"] > fit["D"]:
            count += 1
    return count / B


p2 = bootstrap_pvalue(syn2, fit2, B=100)
print("p-value = {:.2f}".format(p2))
