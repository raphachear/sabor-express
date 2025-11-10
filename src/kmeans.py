import numpy as np
from sklearn.cluster import KMeans

def aplicar_kmeans(G):
    coordenadas = np.array([G.nodes[node]["pos"] for node in G.nodes()])
    kmeans = KMeans(n_clusters=2, random_state=42).fit(coordenadas)
    return kmeans.labels_
