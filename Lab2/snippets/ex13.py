fit_pl = powerlaw.Fit(out_degrees, discrete=True, verbose=False, parameter_ranges={"alpha": [1, 6]})
print("gamma = {:.3f} +- {:.3f}".format(fit_pl.power_law.alpha, fit_pl.power_law.sigma))
print("kmin = {}, D = {:.4f}".format(fit_pl.power_law.xmin, fit_pl.power_law.D))

for alt in ["exponential", "lognormal", "truncated_power_law"]:
    R, p = fit_pl.distribution_compare("power_law", alt, normalized_ratio=True)
    print("power_law vs {:20s}: R = {:6.2f}, p = {:.3f}".format(alt, R, p))

ax = fit_pl.plot_ccdf(marker="o", linestyle="none", markersize=3)
fit_pl.power_law.plot_ccdf(ax=ax, color="r", label="power law")
fit_pl.lognormal.plot_ccdf(ax=ax, color="g", linestyle="--", label="lognormal")
ax.legend()
plt.show()
