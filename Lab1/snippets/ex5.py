# Exercise 5
# DFS tree starting from vertex 0

dfs_t = nx.dfs_tree(g, source=0)

print(dfs_t)
print("DFS tree edges: {}".format(list(dfs_t.edges)))
nx_draw(dfs_t)
