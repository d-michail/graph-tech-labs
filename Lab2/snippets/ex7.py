def log_likelihood(gamma, x, kmin):
    x = x[x >= kmin]
    n = len(x)
    return -n * np.log(zeta(gamma, kmin)) - gamma * np.sum(np.log(x))


gammas = np.linspace(1.5, 4, 200)
lls = [log_likelihood(gm, syn, 1) for gm in gammas]

best = gammas[np.argmax(lls)]
plt.plot(gammas, lls)
plt.axvline(best, color="r", linestyle="--", label="max at {:.2f}".format(best))
plt.xlabel("gamma")
plt.ylabel("ln L(gamma)")
plt.legend()
plt.show()
