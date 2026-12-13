fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
scatter = ax.scatter(
    eigenvectors[:, 0], 
    eigenvectors[:, 1], 
    eigenvectors[:, 2], 
    s=25  # marker size
)
