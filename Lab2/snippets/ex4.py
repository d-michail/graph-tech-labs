out_degrees = np.array(out_degrees)

k_net, P_net = ccdf(out_degrees)

plt.loglog(k_net, P_net, "o", markersize=3)
plt.title("CCDF of out-degrees")
plt.xlabel("Out-degree k")
plt.ylabel("P(K >= k)")
plt.show()
