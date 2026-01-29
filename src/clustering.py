from sklearn.cluster import KMeans

def find_optimal_k(data, max_k=10):
    inertia = []

    for k in range(1, max_k + 1):
        model = KMeans(n_clusters=k, random_state=42)
        model.fit(data)
        inertia.append(model.inertia_)

    return inertia

def apply_kmeans(data, n_clusters=5):
    model = KMeans(n_clusters=n_clusters, random_state=42)
    labels = model.fit_predict(data)
    return labels, model
