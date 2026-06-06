import pandas as pd
from rapidfuzz import fuzz
from tqdm import tqdm

# Enable tqdm for pandas
tqdm.pandas()

# ===== File Names =====
input_file = "input.xlsx"
output_file = "output.xlsx"

# ===== Read Excel =====
df = pd.read_excel(input_file)

# ===== Similarity Function =====
def calculate_similarity(title1, title2):
    if pd.isna(title1) or pd.isna(title2):
        return 0
    
    title1 = str(title1).lower()
    title2 = str(title2).lower()
    
    score1 = fuzz.token_sort_ratio(title1, title2)
    score2 = fuzz.token_set_ratio(title1, title2)
    
    return max(score1, score2)

# ===== Apply Similarity with Progress Bar =====
df["Similarity_Score_%"] = df.progress_apply(
    lambda row: calculate_similarity(row["Amazon_Title"], row["Competitor_Title"]),
    axis=1
)

# ===== Save Output =====
df.to_excel(output_file, index=False)

print("✅ Comparison completed. Output saved as:", output_file)