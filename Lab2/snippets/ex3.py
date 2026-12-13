from numpy.polynomial import Polynomial

poly = Polynomial.fit(log_x, log_p, deg=1)
print(poly.coef)
print(poly)

gamma = -poly.coef[1]
A = np.exp(poly.coef[0])

print("Gamma = {}".format(gamma))
print("A = {}".format(A))
