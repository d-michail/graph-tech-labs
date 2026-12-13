from numpy.polynomial import Polynomial

poly = Polynomial.fit(log_x, log_p, deg=1)
# fit() works on a scaled domain, convert() gives the coefficients of log_x
coef = poly.convert().coef
print(coef)

gamma = -coef[1]
A = np.exp(coef[0])

print("Gamma = {}".format(gamma))
print("A = {}".format(A))
