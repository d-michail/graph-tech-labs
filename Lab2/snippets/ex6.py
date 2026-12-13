k, P = ccdf(syn)

poly = Polynomial.fit(np.log(k), np.log(P), deg=1)
slope = poly.convert().coef[1]

# the CCDF has slope -(gamma - 1)
gamma_ls_ccdf = 1 - slope
print("Least squares on the CCDF: gamma = {:.3f}".format(gamma_ls_ccdf))
