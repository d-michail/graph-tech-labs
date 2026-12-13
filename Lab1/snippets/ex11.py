# Exercise 11

hits_graph = nx.DiGraph()
hits_graph.add_edges_from(
    [
        (0, 1),
        (0, 2),
        (0, 3),
        (1, 2),
        (1, 3),
        (2, 3),
        (4, 1),
        (4, 3),
        (4, 5),
        (4, 7),
        (5, 6),
        (5, 7),
        (5, 8),
        (6, 7),
        (6, 8),
        (7, 8),
    ]
)
nx_draw(hits_graph)

A = nx.to_numpy_array(hits_graph, nodelist=sorted(hits_graph.nodes))
A_T = np.transpose(A)
print("A")
print(A)
print("A^T")
print(A_T)

A_T_A = A_T @ A
print("A^T A")
print(A_T_A)
