# Knowledge Fusion and Visualization for Unsafe Behavior Knowledge Graph

This repository contains the Python implementation for the **Knowledge Fusion and Visualization** module presented in the paper: 
> *"Causal chain analysis of unsafe behaviors of construction workers based on automatic generation of knowledge graph and complex networks"*

Specifically, this repository provides the code for mapping knowledge entities into continuous vector spaces, fusing synonymous entities via Hierarchical Agglomerative Clustering (HAC), and visualizing the semantic clusters using Principal Component Analysis (PCA).

## 📖 Overview

In the construction of the Unsafe Behavior Knowledge Graph (UBKG), unstructured text extraction often results in synonymous entities (e.g., "inadequate safety training" and "no safety training has been conducted"). To reduce the KG scale and form a concise weighted complex network, we employ the following pipeline:
1. **Knowledge Embedding**: Utilizing the `text2vec-base-chinese-paraphrase` model (based on CoSENT) to encode entity texts into 768-dimensional dense vectors.
2. **Knowledge Clustering**: Applying Hierarchical Agglomerative Clustering (HAC) with Ward's linkage method to group semantically similar entities.
3. **PCA Visualization**: Reducing the high-dimensional vectors to 2D space for intuitive visualization and validation of the clustering boundaries.

## 📂 Repository Structure

```text
├── README.md                   # This file
├── requirements.txt            # Python dependencies
├── 1_knowledge_embedding.py    # Step 1: Text vectorization using Text2Vec
├── 2_hac_clustering.py         # Step 2: Hierarchical Agglomerative Clustering
├── 3_pca_visualization.py      # Step 3: PCA dimensionality reduction and plotting
└── data/                       # Folder for input/output data (Not included in repo)