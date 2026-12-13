fit_net = powerlaw.Fit(out_degrees, discrete=True, verbose=False, parameter_ranges={"alpha": [1, 6]})

kmin = fit_net.power_law.xmin
print("gamma = {:.3f} +- {:.3f}".format(fit_net.power_law.alpha, fit_net.power_law.sigma))
print("kmin = {}, D = {:.4f}".format(kmin, fit_net.power_law.D))
print("Fraction of vertices with degree >= kmin: {:.1%}".format(np.mean(out_degrees >= kmin)))

for alt in ["exponential", "lognormal"]:
    R, p = fit_net.distribution_compare("power_law", alt, normalized_ratio=True)
    print("power law vs {}: R = {:.2f}, p = {:.3f}".format(alt, R, p))
