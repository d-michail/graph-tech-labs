g = nx.read_edgelist(filename, create_using=nx.DiGraph)

print("Number of vertices: {}".format(g.number_of_nodes()))
print("Number of edges: {}".format(g.number_of_edges()))
print("Graph: {}".format(g))
