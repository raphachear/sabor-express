from grafo import criar_grafo, a_star_path
from kmeans import aplicar_kmeans
import matplotlib.pyplot as plt
import networkx as nx

G = criar_grafo()
labels = aplicar_kmeans(G)
pos = nx.get_node_attributes(G, "pos")
nx.draw(G, pos, with_labels=True, node_color=labels, cmap=plt.cm.viridis, node_size=1000)
edge_labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
plt.title("Grafo da Cidade com Agrupamento de Entregas (K-Means)")
plt.savefig("outputs/grafo.png")
plt.show()

caminho_otimizado = a_star_path(G, "Bairro A", "Bairro F")
print("Caminho otimizado:", caminho_otimizado)
