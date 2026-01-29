import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_and_preprocess_data(filepath):
    
    data = pd.read_csv(filepath)

    features = data[[
        "Age",
        "Annual Income (k$)",
        "Spending Score (1-100)"
    ]]

    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)

    return data, scaled_features
