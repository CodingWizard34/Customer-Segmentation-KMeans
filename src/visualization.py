import matplotlib.pyplot as plt
import seaborn as sns

def plot_elbow(inertia):
    plt.plot(range(1, len(inertia) + 1), inertia, marker='o')
    plt.xlabel("Number of Clusters (k)")
    plt.ylabel("Inertia")
    plt.title("Elbow Method")
    plt.show()

def plot_clusters(data, labels):
    sns.scatterplot(
        x=data["Annual Income (k$)"],
        y=data["Spending Score (1-100)"],
        hue=labels,
        palette="viridis"
    )
    plt.title("Customer Segmentation")
    plt.show()
