# Exercise 1
# The wheel graph: a center vertex (0) connected to a cycle of 10 vertices (1..10)

ex1_graph = nx.Graph()

for v in range(1, 11):
    ex1_graph.add_edge(0, v)
    ex1_graph.add_edge(v, v % 10 + 1)

# Equivalent: ex1_graph = nx.wheel_graph(11)

print(ex1_graph)
