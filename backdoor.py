import networkx as nx
import matplotlib.pyplot as plt

def build_confounder_graph(distance):
    """
    Construct graph:
    U -> ... -> X  (distance edges)
    U -> Y
    """
    G = nx.DiGraph()

    G.add_node("U")
    prev = "U"

    # Build chain U -> A1 -> ... -> A_{distance-1} -> X
    for i in range(1, distance):
        node = f"A{i}"
        G.add_edge(prev, node)
        prev = node

    G.add_edge(prev, "X")

    # Direct edge to Y to ensure confounding
    G.add_edge("U", "Y")

    return G

def local_confounder_detect(G, radius):
    """
    Detect common ancestor within radius of X.
    """
    # Reverse graph for ancestor distances
    GR = G.reverse()

    # Distances from X upward (ancestors)
    lengths = nx.single_source_shortest_path_length(GR, "X", cutoff=radius)

    local_ancestors = set(lengths.keys())

    for node in local_ancestors:
        if nx.has_path(G, node, "Y"):
            return True
    return False

def full_confounder_detect(G):
    ancestors_X = nx.ancestors(G, "X")
    ancestors_Y = nx.ancestors(G, "Y")
    return len(ancestors_X & ancestors_Y) > 0

# Parameters
max_distance = 15
radius = 4

local_correct = []
global_correct = []

for d in range(1, max_distance + 1):
    G = build_confounder_graph(d)

    local_detect = local_confounder_detect(G, radius)
    full_detect = full_confounder_detect(G)

    local_correct.append(int(local_detect == full_detect))
    global_correct.append(1)  # always correct by construction

plt.figure()
plt.plot(range(1, max_distance + 1), local_correct)
plt.plot(range(1, max_distance + 1), global_correct)
plt.xlabel("Distance of confounder from X")
plt.ylabel("Detection Accuracy")
plt.title("Backdoor Detection: Local vs Global")
plt.show()


