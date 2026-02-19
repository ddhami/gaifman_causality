# -*- coding: utf-8 -*-
"""
Created on Thu Feb 19 13:59:43 2026

@author: 20235645
"""

import networkx as nx
import matplotlib.pyplot as plt

def build_frontdoor_graph(mediator_depth=5, bypass_depth=None):
    """
    mediator_depth: depth before reaching Z
    bypass_depth: length of bypass path (None = no bypass)
    """
    G = nx.DiGraph()

    # Build main mediated path X -> ... -> Z
    prev = "X"
    for i in range(1, mediator_depth + 1):
        node = f"A{i}"
        G.add_edge(prev, node)
        prev = node
    G.add_edge(prev, "Z")

    # Z -> Y
    G.add_edge("Z", "Y")

    # Optional bypass
    if bypass_depth is not None:
        prev = "X"
        for i in range(1, bypass_depth + 1):
            node = f"C{i}"
            G.add_edge(prev, node)
            prev = node
        G.add_edge(prev, "Y")

    return G

def local_frontdoor_detect(G, radius):
    """
    Detect whether there exists a path from X to Y
    within radius r that does NOT pass through Z.
    """
    for path in nx.all_simple_paths(G, "X", "Y"):
        if len(path) - 1 <= radius:
            if "Z" not in path:
                return False  # Z does NOT intercept all visible paths
    return True

def global_frontdoor_detect(G):
    """
    True test: does Z intercept all paths from X to Y?
    """
    for path in nx.all_simple_paths(G, "X", "Y"):
        if "Z" not in path:
            return False
    return True

# Parameters
radius = 5
max_bypass_depth = 40
mediator_depth = 5  # fixed

local_correct = []
global_correct = []

for d in range(1, max_bypass_depth + 1):

    G_base = build_frontdoor_graph(mediator_depth, bypass_depth=None)
    G_bypass = build_frontdoor_graph(mediator_depth, bypass_depth=d)

    local_diff = (
        local_frontdoor_detect(G_base, radius)
        != local_frontdoor_detect(G_bypass, radius)
    )

    global_diff = (
        global_frontdoor_detect(G_base)
        != global_frontdoor_detect(G_bypass)
    )

    local_correct.append(int(local_diff))
    global_correct.append(int(global_diff))

plt.figure()
plt.plot(range(1, max_bypass_depth + 1), local_correct)
plt.plot(range(1, max_bypass_depth + 1), global_correct)
plt.xlabel("Bypass path depth")
plt.ylabel("Distinguishable (1=yes)")
plt.title("Frontdoor Detection: Local vs Global")
plt.show()
