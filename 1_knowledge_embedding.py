import os
import pandas as pd
from text2vec import SentenceModel

# ================= Path Configuration =================
# Get the absolute directory of the current script as the base path
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 

# It is recommended to use relative paths. Please ensure the corresponding folders exist in the same directory as the code.
# If you have your own local absolute paths, you can also directly replace the strings below.
MODEL_PATH = os.path.join(BASE_DIR, "models", "paraphrase_model") 
INPUT_FILE = os.path.join(BASE_DIR, "data", "Acc8.txt")
OUTPUT_FILE = os.path.join(BASE_DIR, "output", "text_vectors.csv")
# ======================================================

# 1. Load the local model
# Note: If you do not want to keep the model locally, text2vec also supports passing the model name directly for automatic downloading:
# model = SentenceModel("shibing624/text2vec-base-chinese-paraphrase")
model = SentenceModel(MODEL_PATH)

# 2. Read the text file
try:
    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        text_content = f.read()
except UnicodeDecodeError:
    with open(INPUT_FILE, 'r', encoding='gbk') as f:
        text_content = f.read()
except FileNotFoundError:
    print(f"Error: Cannot find input file {INPUT_FILE}. Please check the data folder!")
    exit(1)

# 3. text preprocessing and vectorization
text_list = [text.strip() for text in text_content.split('\n') if text.strip()]
vectors = model.encode(text_list, show_progress_bar=True)

# 4. Save the results (ensure the output folder exists)
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
vec_df.to_csv(OUTPUT_FILE, index=False, encoding='utf-8-sig')
print(f"Results saved to: {OUTPUT_FILE}")