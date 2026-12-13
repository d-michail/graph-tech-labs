fit_net = fit_power_law(out_degrees)
print(
    "kmin = {}, gamma = {:.3f} +- {:.3f}, D = {:.4f}".format(
        fit_net["kmin"], fit_net["gamma"], fit_net["sigma"], fit_net["D"]
    )
)
print(
    "The tail has {} of {} vertices ({:.1%})".format(
        fit_net["n_tail"], len(out_degrees), fit_net["n_tail"] / len(out_degrees)
    )
)

# CCDF of the tail together with the fitted model
tail = out_degrees[out_degrees >= fit_net["kmin"]]
k_tail, S_tail = ccdf(tail)
P_tail = zeta(fit_net["gamma"], k_tail) / zeta(fit_net["gamma"], fit_net["kmin"])
plt.loglog(k_tail, S_tail, "o", markersize=3, label="data (tail)")
plt.loglog(k_tail, P_tail, "r-", label="power law, gamma = {:.2f}".format(fit_net["gamma"]))
plt.xlabel("Out-degree k")
plt.ylabel("P(K >= k)")
plt.legend()
plt.show()

p_net = bootstrap_pvalue(out_degrees, fit_net, B=100)
print("p-value = {:.2f}".format(p_net))
