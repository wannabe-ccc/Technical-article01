import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import dendrogram, linkage, fcluster
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
import warnings
warnings.filterwarnings('ignore')

# ================= Path Configuration =================
# Get the absolute directory of the current script as the base path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Input file: The vectorized entity features (e.g., output from Step 1 or PCA)
INPUT_FILE = os.path.join(BASE_DIR, "data", "input_features.xlsx") 
# Output file: Clustering results with assigned labels
OUTPUT_FILE = os.path.join(BASE_DIR, "output", "clustering_results.xlsx")
# ======================================================

# 1. Basic setup and data loading
# Note: Chinese font settings have been removed for better cross-platform compatibility in English environments.
# If you need to plot Chinese characters later, you can add: plt.rcParams['font.sans-serif'] = ['Arial']

if not os.path.exists(INPUT_FILE):
    print(f"Error: Cannot find input file {INPUT_FILE}. Please check the data folder!")
    exit(1)

# Read the feature matrix (header=None assumes the input file has no column headers)
df = pd.read_excel(INPUT_FILE, header=None)

# 2. Data preprocessing (Standardization)
scaler = StandardScaler()
df_scaled = scaler.fit_transform(df)

# 3. Core computation of Hierarchical Agglomerative Clustering (Ward method)
# Ward minimizes the within-cluster variance
Z_ward = linkage(df_scaled, method='ward', metric='euclidean')  

# 4. Generation of clustering results
# Scheme: Distance threshold 30 (natural partition based on similarity)
# Note: You may need to adjust the threshold 't' based on your specific dataset's distance distribution.
distance_threshold = 30 
clusters = fcluster(Z_ward, t=distance_threshold, criterion='distance')

# 5. Clustering quality evaluation (Silhouette score)
sil_score = silhouette_score(df_scaled, clusters)
print(f"Silhouette Score for distance threshold {distance_threshold}: {sil_score:.4f}")
print(f"Number of clusters formed: {len(np.unique(clusters))}")

# 6. Save results
# Renamed columns from Chinese to English for standard academic formatting
result_df = pd.DataFrame({
    'Entity_ID': range(1, len(df) + 1),
    f'Cluster_Label_Dist{distance_threshold}': clusters
})

# Concatenate the original features with the clustering results
result_df = pd.concat([result_df, df.reset_index(drop=True)], axis=1)

# Ensure the output directory exists before saving
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
result_df.to_excel(OUTPUT_FILE, index=False)
print(f"Clustering results saved to: {OUTPUT_FILE}")