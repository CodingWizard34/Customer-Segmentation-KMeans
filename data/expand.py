import pandas as pd
import numpy as np
import os


df = pd.read_csv("Mall_Customers.csv")


synthetic_data = []

for _ in range(5):  
    temp = df.copy()
    temp["Age"] += np.random.randint(-2, 3, size=len(df))
    temp["Annual Income (k$)"] += np.random.randint(-5, 6, size=len(df))
    temp["Spending Score (1-100)"] += np.random.randint(-5, 6, size=len(df))
    synthetic_data.append(temp)


expanded_df = pd.concat(synthetic_data, ignore_index=True)

output_path = os.path.join(os.path.dirname(__file__), "customers_1000.csv")
expanded_df.to_csv(output_path, index=False)

print(f"Dataset expanded to {len(expanded_df)} records")
print(f"Saved as: {output_path}")
