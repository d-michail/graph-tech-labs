# Exercise 4
# Print in and out degrees for all vertices in graph dg

for v in dg.nodes:
    print("Node {} has in-degree {} and out-degree {}".format(v, dg.in_degree(v), dg.out_degree(v)))
