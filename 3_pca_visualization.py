import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
# ... (other imports) ...
# ================= Path Configuration =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_EXCEL = os.path.join(BASE_DIR, "data", "Sce9.xlsx") # or the clustered result file
OUTPUT_PNG = os.path.join(BASE_DIR, "output", "pca_visualization.png")
# ======================================================

# 1. Read the data
if not os.path.exists(INPUT_EXCEL):
    print(f"Error: Cannot find file {INPUT_EXCEL}. Please run the previous steps first or check the path!")
    exit(1)
df = pd.read_excel(INPUT_EXCEL)

# 2. Data preprocessing
# Separate features, labels and indices
ids = df['ID1'].values  # Data index
labels = df['ID2'].values  # Cluster labels
features = df.iloc[:, 2:].values  # 768‑dimensional feature vectors
# Standardization (mandatory before PCA)
scaler = StandardScaler()
features_scaled = scaler.fit_transform(features)

# 3. Perform PCA dimensionality reduction
pca = PCA(n_components=2)  # Reduce dimension to 2D
features_pca = pca.fit_transform(features_scaled)
print(f"\nPCA reduced feature shape: {features_pca.shape}")
print(f"Explained variance ratio of the first principal component: {pca.explained_variance_ratio_[0]:.4f}")
print(f"Explained variance ratio of the second principal component: {pca.explained_variance_ratio_[1]:.4f}")
print(f"Total explained variance ratio: {np.sum(pca.explained_variance_ratio_):.4f}")

# 4. Organize result data
pca_result = pd.DataFrame({
    'ID1': ids,
    'ID2': labels,
    'PC1': features_pca[:, 0],
    'PC2': features_pca[:, 1]
})

# 5. Visualize the PCA results
fig, ax = plt.subplots(figsize=(8, 6))
# Red‑to‑purple color gradient
cmap = plt.cm.rainbow
norm = plt.Normalize(vmin=1, vmax=10)
# Plot1: Full PCA scatter plot (red‑to‑purple gradient)
scatter1 = ax.scatter(
    features_pca[:, 0], features_pca[:, 1],
    c=labels,
    cmap=cmap,
    norm=norm,
    alpha=0.7,
    s=30,
    edgecolors='white',
    linewidths=0.5
)
ax.set_xlabel(f'Principal Component 1: {pca.explained_variance_ratio_[0]:.2%}', fontsize=12, fontweight='bold')
ax.set_ylabel(f'Principal Component 2: {pca.explained_variance_ratio_[1]:.2%}', fontsize=12, fontweight='bold')
ax.grid(False)
ax.set_facecolor('#f8f9fa')
# Color bar
cbar1 = plt.colorbar(scatter1, ax=ax, shrink=0.8)
cbar1.set_label('Cluster Index', fontsize=11, fontweight='bold')
cbar1.set_ticks(range(1, 10, 1))

# Save the image (ensure the output folder exists)
os.makedirs(os.path.dirname(OUTPUT_PNG), exist_ok=True)
plt.savefig(OUTPUT_PNG, dpi=300, bbox_inches='tight', facecolor='white')
print(f"Image saved to: {OUTPUT_PNG}")
plt.close()