import networkx as nx
import matplotlib.pyplot as plt

def build_chain_graph(n, break_last_edge=False):
    """
    Build chain: X -> V1 -> ... -> Vn -> Y
    If break_last_edge=True, remove edge Vn -> Y
    """
    G = nx.DiGraph()
    nodes = ["X"] + [f"V{i}" for i in range(1, n+1)] + ["Y"]
    G.add_nodes_from(nodes)
    
    # Add chain edges
    for i in range(len(nodes) - 1):
        G.add_edge(nodes[i], nodes[i+1])
    
    if break_last_edge:
        G.remove_edge(f"V{n}", "Y")
    
    return G

def local_reachable(G, source, target, radius):
    """
    Check if target is within directed distance <= radius from source.
    """
    lengths = nx.single_source_shortest_path_length(G, source, cutoff=radius)
    return target in lengths

def global_reachable(G, source, target):
    """
    Check full reachability (transitive closure via DFS).
    """
    return nx.has_path(G, source, target)

# Parameters
max_chain_length = 40
radius = 5

local_results = []
global_results = []

for n in range(1, max_chain_length + 1):
    G1 = build_chain_graph(n, break_last_edge=False)
    G2 = build_chain_graph(n, break_last_edge=True)

    # Local distinguishability
    local_diff = (
        local_reachable(G1, "X", "Y", radius)
        != local_reachable(G2, "X", "Y", radius)
    )
    
    # Global distinguishability
    global_diff = (
        global_reachable(G1, "X", "Y")
        != global_reachable(G2, "X", "Y")
    )

    local_results.append(int(local_diff))
    global_results.append(int(global_diff))

# Plot
plt.figure()
plt.plot(range(1, max_chain_length + 1), local_results)
plt.plot(range(1, max_chain_length + 1), global_results)
plt.xlabel("Chain length (n)")
plt.ylabel("Distinguishable (1=yes)")
plt.title("Local vs Global Distinguishability")
plt.show()
