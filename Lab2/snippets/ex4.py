def ccdf(degrees):
    k, cnt = np.unique(degrees, return_counts=True)
    # number of values >= k, divided by n
    P = cnt[::-1].cumsum()[::-1] / len(degrees)
    return k, P


k, P = ccdf(syn)
print(k[:5], P[:5])

plt.loglog(k, P, "o", markersize=3)
plt.title("CCDF")
plt.xlabel("k")
plt.ylabel("P(K >= k)")
plt.show()
