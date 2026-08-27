# Knowledge Fusion and Visualization for Unsafe Behavior Knowledge Graph

This repository contains the Python implementation for the **Knowledge Fusion and Visualization** module presented in the paper: 
> *"Causal chain analysis of unsafe behaviors of construction workers based on automatic generation of knowledge graph and complex networks"*

Specifically, this repository provides the code for mapping knowledge entities into continuous vector spaces, fusing synonymous entities via Hierarchical Agglomerative Clustering (HAC), and visualizing the semantic clusters using Principal Component Analysis (PCA).

## Overview

In the construction of the Unsafe Behavior Knowledge Graph (UBKG), unstructured text extraction often results in synonymous entities (e.g., "inadequate safety training" and "no safety training has been conducted"). To reduce the KG scale and form a concise weighted complex network, we employ the following pipeline:
1. **Knowledge Embedding**: Utilizing the `text2vec-base-chinese-paraphrase` model (based on CoSENT) to encode entity texts into 768-dimensional dense vectors.
2. **Knowledge Clustering**: Applying Hierarchical Agglomerative Clustering (HAC) with Ward's linkage method to group semantically similar entities.
3. **PCA Visualization**: Reducing the high-dimensional vectors to 2D space for intuitive visualization and validation of the clustering boundaries.

## Repository Structure

```
Technical-article01/
├── 1_knowledge_embedding.py   # Step 1: Entity text vectorization via text2vec
├── 2_hac_clustering.py        # Step 2: Hierarchical Agglomerative Clustering (Ward)
├── 3_pca_visualization.py     # Step 3: PCA dimensionality reduction & scatter plot
├── requirements.txt            # Python dependencies
├── Summary of metrics for the overall network and subnetworks.xlsx   # Complex network metrics summary (Data file)
├── README.md                   # This file
├── data_sample/                # Sample input data for demonstration
│   ├── data_readme.txt        # Data availability note
│   ├── sample_Per.txt         # Sample entity texts (Person category)
│   └── sample_input_features.xlsx  # Sample pre-computed feature matrix
├── models/                     # Placeholder for the pre-trained embedding model
│   └── models_readme.txt      # Model download instructions
└── output/                     # Output directory (generated at runtime)
    └── .gitkeep
```

### File Descriptions

| File | Description |
|------|-------------|
| `1_knowledge_embedding.py` | Loads the `text2vec-base-chinese-paraphrase` model, reads entity text files (one entity per line), encodes them into 768-dimensional vectors, and saves the result as a CSV file. |
| `2_hac_clustering.py` | Reads a feature matrix (`.xlsx`), standardizes features, performs HAC with the Ward linkage method using a distance threshold, evaluates clustering quality via the Silhouette score, and exports labeled results. |
| `3_pca_visualization.py` | Takes the clustered feature matrix, reduces dimensionality to 2D via PCA, and generates a high-resolution (300 DPI) scatter plot colored by cluster index. |
| `Summary of metrics for the overall network and subnetworks.xlsx` | A data file containing the summary of metrics for the overall network and subnetworks (complex network indicators). **Note:** This is a data reference file, not executable code. |
| `requirements.txt` | Lists all required Python packages: `pandas`, `numpy`, `matplotlib`, `scikit-learn`, `scipy`, `text2vec`, `openpyxl`. |
| `data_sample/` | Contains a small subset of entity texts and a pre-computed feature matrix for testing the pipeline without the full dataset. |
| `models/` | Intended to hold the downloaded `shibing624/text2vec-base-chinese-paraphrase` model files. |
| `output/` | Automatically populated with vectorized CSVs, clustering result Excel files, and PCA visualization images. |

---

## Usage

### 1. Environment Setup

**Requirements:** Python 3.8+

```bash
# Clone the repository
git clone https://github.com/wannabe-ccc/Technical-article01.git
cd Technical-article01

# Install dependencies
pip install -r requirements.txt
```

### 2. Download the Pre-trained Model

The embedding step requires the `shibing624/text2vec-base-chinese-paraphrase` model from Hugging Face. Download it and place the model files under the `models/paraphrase_model/` directory:

```bash
# Option A: Use huggingface-cli
huggingface-cli download shibing624/text2vec-base-chinese-paraphrase --local-dir models/paraphrase_model

# Option B: Let text2vec auto-download at runtime
# (uncomment the corresponding line in 1_knowledge_embedding.py)
```

> If you prefer not to store the model locally, `1_knowledge_embedding.py` supports passing the model name directly to `SentenceModel()` for automatic download. See the inline comments in the script.

### 3. Prepare Input Data

Place your entity text files in the `data/` directory (create it if it does not exist). Each text file should contain **one entity per line**, representing entities of a specific category (e.g., Person, Equipment, Management).

A sample file is provided in `data_sample/sample_Per.txt` for reference.

### 4. Run the Pipeline

Execute the scripts **in sequence**, as each step's output feeds into the next:

#### Step 1 — Knowledge Embedding

```bash
python 1_knowledge_embedding.py
```

- **Input:** Entity text file (`data/.txt` by default)
- **Output:** Vectorized entity features (`output/text_vectors.csv`)
- **Model:** `shibing624/text2vec-base-chinese-paraphrase` (768-dim output)

> **Note:** The script reads `data/.txt` by default. Modify the `INPUT_FILE` path in the script to point to your entity file. The output CSV can be converted to `.xlsx` for use in Step 2.

#### Step 2 — Hierarchical Agglomerative Clustering

```bash
python 2_hac_clustering.py
```

- **Input:** Feature matrix in `.xlsx` format (`data/input_features.xlsx` by default, no column headers)
- **Output:** Clustering results with labels (`output/clustering_results.xlsx`)
- **Method:** Ward linkage, Euclidean distance, distance threshold = 30 (adjustable)
- **Evaluation:** Silhouette score reported in console

> **Key parameters** (editable in the script):
> - `distance_threshold`: Controls the granularity of clustering. Lower values produce more, tighter clusters; higher values produce fewer, broader clusters. Adjust based on your dataset's distance distribution.
> - `INPUT_FILE` / `OUTPUT_FILE`: Paths for input features and output results.

#### Step 3 — PCA Visualization

```bash
python 3_pca_visualization.py
```

- **Input:** Clustered result file with columns `ID1` (index), `ID2` (cluster label), and 768-dim feature columns (`data/Sce9.xlsx` by default)
- **Output:** 2D PCA scatter plot (`output/pca_visualization.png`, 300 DPI)
- **Color mapping:** Cluster index represented via a rainbow color gradient

> The script prints the explained variance ratio of each principal component to the console, helping assess how much variance the 2D projection captures.

### 5. Expected Output

After running all three steps, the `output/` directory will contain:

```
output/
├── text_vectors.csv          # 768-dim vector representations of entities
├── clustering_results.xlsx   # Entity IDs, cluster labels, and original features
└── pca_visualization.png     # 2D PCA scatter plot colored by cluster
```
### 6. Description of the indicators of weighted complex networks

`Summary of metrics for the overall network and subnetworks.xlsx` file is independent of the previous pipeline and only presents various indicators of the nodes in weighted complex networks. The indicators included in the file are degree, out-degree, in-degree, strength, out-strength, in-strength, and betweenness centrality. Tables in original paper only shows the top 3 nodes for each indicator value. Therefore, this file can better assist readers in understanding the development of the results and discussions presented in the article.

### Troubleshooting

| Issue | Solution |
|-------|----------|
| `FileNotFoundError` for input data | Ensure the `data/` directory exists and contains the expected input file. Check the `INPUT_FILE` path in each script. |
| Model loading failure | Verify that model files are placed in `models/paraphrase_model/`, or use the auto-download option by passing the model name string to `SentenceModel()`. |
| Too many / too few clusters | Adjust the `distance_threshold` parameter in `2_hac_clustering.py`. A smaller threshold yields more clusters; a larger threshold yields fewer. |
| Chinese text display in plots | Chinese font settings have been removed for cross-platform compatibility. To render Chinese labels, add `plt.rcParams['font.sans-serif'] = ['SimHei']` (or your system's Chinese font) and `plt.rcParams['axes.unicode_minus'] = False`. |
| `openpyxl` related errors | Ensure `openpyxl` is installed (`pip install openpyxl`), as it is required for reading/writing `.xlsx` files. |

---

## Data Availability

### Sample Data

Due to data privacy and size constraints, only **sample data** is provided in this repository:

- `data_sample/sample_Per.txt` — A subset of entity texts from the *Person* category (25 entities), demonstrating the input format for Step 1.
- `data_sample/sample_input_features.xlsx` — A pre-computed feature matrix that can be used directly as input for Step 2 (HAC clustering) and Step 3 (PCA visualization), allowing users to test the clustering and visualization pipeline without running the embedding step.

### Full Dataset

The raw accident investigation reports and the extracted UBKG triples used in this study are not publicly uploaded to GitHub due to size limits and data privacy policies.

For any questions regarding the code or the paper, please contact the corresponding author (Email: zjumaoyihua@163.com).

### Pre-trained Model

The `shibing624/text2vec-base-chinese-paraphrase` model is publicly available on Hugging Face:

- **Model page:** https://huggingface.co/shibing624/text2vec-base-chinese-paraphrase
- **License:** Please refer to the model card on Hugging Face for licensing terms.

---

## Citation

If you use this code or the associated methodology in your research, please cite the original paper.

## License

This project is provided for research and educational purposes. Please refer to the paper and associated data sources for any usage restrictions.
