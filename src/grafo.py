import networkx as nx

def criar_grafo():
    G = nx.Graph()
    bairros = [
        ("Bairro A", {"pos": (0, 0)}),
        ("Bairro B", {"pos": (2, 3)}),
        ("Bairro C", {"pos": (4, 1)}),
        ("Bairro D", {"pos": (6, 4)}),
        ("Bairro E", {"pos": (8, 2)}),
        ("Bairro F", {"pos": (10, 5)}),
    ]
    G.add_nodes_from(bairros)
    ruas = [
        ("Bairro A", "Bairro B", 3),
        ("Bairro A", "Bairro C", 5),
        ("Bairro B", "Bairro D", 2),
        ("Bairro C", "Bairro D", 4),
        ("Bairro C", "Bairro E", 6),
        ("Bairro D", "Bairro F", 3),
        ("Bairro E", "Bairro F", 2),
    ]
    G.add_weighted_edges_from(ruas)
    return G

def a_star_path(graph, start, end):
    return nx.astar_path(graph, start, end, heuristic=None, weight="weight")
