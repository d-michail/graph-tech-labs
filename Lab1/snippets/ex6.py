# Exercise 6
# Create the graph above as a DiGraph in NetworkX

ya_dg = nx.DiGraph()

ya_dg.add_edges_from(
    [
        (0, 2),
        (1, 0),
        (1, 2),
        (2, 1),
        (2, 3),
        (3, 2),
        (3, 4),
        (3, 5),
        (4, 5),
        (5, 2),
    ]
)

print(ya_dg)
nx_draw(ya_dg)
