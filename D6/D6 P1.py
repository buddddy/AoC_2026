from collections import Counter


def remove_node(dictionary: dict[str, list[str]], node: str):

    neighbours = dictionary[node]

    for neighbour in neighbours:
        dictionary[neighbour].remove(node)

    dictionary.pop(node)


def remove_corners(dictionary: dict[str, list[str]]):

    corners = []
    middle = []

    for node in dictionary:
        if len(dictionary[node]) == 2:
            corners.append(node)

    connections = set()


    for corner in corners:
        connections.update(dictionary[corner])
        remove_node(dictionary, corner)


    if len(connections) == 4:
        intermediate_connections = []

        for connection in connections:
            intermediate_connections.append(dictionary[connection])

        c = Counter()
        for nodes in intermediate_connections:
            for intermediate in list(nodes):
                c[intermediate] += 1


        middle = list(c.most_common(1))
        print(middle[0][0])
  


    for connection in connections:
        if connection in dictionary:
            remove_node(dictionary, connection)    
            #key_list.remove(connection)        






all_nodes = {}

with open("D6/D6 input.txt", "r") as file:
    for line in file:
        node, neighbours = line.strip().split("-")      
        neighbours = neighbours.split(",")
        all_nodes[node] = neighbours


all_keys = list(all_nodes.keys())

#adding missing nodes
for node in all_keys:
    for neighbour in all_nodes[node]:
        if neighbour not in all_keys:
            all_nodes[neighbour] = [node]
            all_keys.append(neighbour)

#adding missing neighbours to existing nodes
for node in all_keys:
    for neighbour in all_nodes[node]:
        if neighbour in all_keys and node not in all_nodes[neighbour]:
            all_nodes[neighbour].append(node)


for i in range(210):

    remove_corners(all_nodes)
    #print(all_nodes, all_keys)





