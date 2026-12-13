in_degrees = sorted((d for n, d in g.in_degree()), reverse=True)
out_degrees = sorted((d for n, d in g.out_degree()), reverse=True)

plt.subplot(2, 1, 1)
plt.title("In-Degree rank plot")
plt.xlabel("Rank")
plt.ylabel("In-Degree")
plt.plot(in_degrees, "b.:")

plt.subplot(2, 1, 2)
plt.title("Out-Degree rank plot")
plt.xlabel("Rank")
plt.ylabel("Out-Degree")
plt.plot(out_degrees, "b.:")

plt.tight_layout()
plt.show()
