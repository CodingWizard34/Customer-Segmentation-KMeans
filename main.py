from src.data_preprocessing import load_and_preprocess_data
from src.clustering import find_optimal_k, apply_kmeans
from src.visualization import plot_elbow, plot_clusters
import os

def main():
    data_path = os.path.join("data", "customers_1000.csv")

    data, scaled_data = load_and_preprocess_data(data_path)

    inertia = find_optimal_k(scaled_data)
    plot_elbow(inertia)

    labels, model = apply_kmeans(scaled_data, n_clusters=5)

    data["Cluster"] = labels

    plot_clusters(data, labels)

    output_path = os.path.join("data", "segmented_customers.csv")
    data.to_csv(output_path, index=False)

    print("Customer segmentation completed successfully.")

if __name__ == "__main__":
    main()
