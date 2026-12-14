# METCS 526 Fall 2026 - FINAL EXAM
# Author: Tyler Hunt; Professor: Dr. David Mellor

import sys

#------------------------------PROBLEM 3: PARK TRAILS W/ KRUSKAL'S ALGORITHM----------------------------

def kruskal(vertices:list, edges:list):
    '''
    Determines if a Minimum Spanning Tree exists given a list of vertices and edges,
    then prints a message stating whether the nodes can be connected via MST followed
    by a list of the edges and weights if so.

    PARAMETERS
        vertices:LIST<STRING>
            A list of the names of vertices in the graph
        edges:LIST<(INT, STRING, STRING)>
            A list of tuples giving edge weights, the source node, and the destination node
    RETURN
        None
    '''
    # Begin with every vertex in its own group
    groups = []

    # Keep a dictionary mapping each vertex to its group leader. All vertices are their own group leaders initially
    leaders = dict()
    target_edges = len(vertices) - 1
    # Create groups for each individual vertex, and set each group leader
    for vertex in vertices:
        groups.append([vertex])
        leaders[vertex] = vertex
    accepted_edges = []

    # The MST for <= 1 vertices has 0 edges
    if len(vertices) > 1:
        # Attempt to add every edge to the spanning tree
        for edge in edges:
            # Find the group leaders for each vertex that the current edge connects
            leader1 = find(leaders, edge[1])
            leader2 = find(leaders, edge[2])

            # If the group leaders are different, then the edge can be added to the tree (UNION)
            if leader1 != leader2:
                accepted_edges.append(edge)
                # Find the indices of the groups containing each vertex
                g1, g2 = -1, -1
                for i in range(len(groups)):
                    if leader1 in groups[i]:
                        g1 = i
                    elif leader2 in groups[i]:
                        g2 = i
                    if g1 > -1 and g2 > -1:
                        break
                # Make the second vertex report to the first as the overall leader
                leaders[leader2] = leader1

                # Add group 2's vertices to group 1, and remove the old group 2 from the list of groups
                group2 = groups[g2]
                groups[g1] += group2
                groups.pop(g2)

            # Once we have accepted n-1 edges, the MST is complete.
            if len(accepted_edges) == target_edges:
                break

    # Print out a message corresponding to if the MST was completed or not.
    if len(accepted_edges) < target_edges:
        print("Cannot connect all sites")
    else:
        # Print out each edge in weight order if the MST is complete
        print(f"Trails to pave:")
        cost = 0
        for edge in accepted_edges:
            print("  ", edge[1], edge[2], edge[0])
            cost += edge[0]
        print(f"Total cost: {cost}")

def find(leaders:dict, vertex):
    '''
    Helper function for kruskal's algorithm that finds the "leader" of the
    current vertex group by traversing the dictionary of leader vertices until
    a leader is found (vertex that maps to itself)

    PARAMETERS
        leaders:DICT<STRING:STRING>
            A dictionary mapping string vertex names to their parent.
            A vertex mapping to itself indicates the leader of a group.
        vertex:STRING
            The name of the vertex to find its leader
    RETURN
        STRING
            The name of the vertex that's the leader of the parameter vertex's group
    '''
    curr_vertex = vertex
    # Keep moving up the group's chain until the leader is found
    while not leaders[curr_vertex] == curr_vertex:
        curr_vertex = leaders[curr_vertex]
    return curr_vertex


def read_input(trails:list):
    '''
    Reads stdin for the names of all the vertices (park locations) and edges
    with corresponding weights between the vertices.
    '''
    locations = input()
    locations = locations.strip().split(" ")
    for line in sys.stdin:
        line = line.strip().split(" ")
        trails.append((int(line[2]), line[0], line[1]))
    return locations    

def main():
    trails = []
    locations = read_input(trails)
    trails.sort(key=lambda x: x[0]) # Sort ties by input order, not alphabetical
    kruskal(locations, trails)

if __name__ == "__main__":
    main()