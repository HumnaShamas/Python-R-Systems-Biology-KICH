import pandas as pd
import numpy as np
from scipy import stats

file_path = "/mnt/d/Systems_Biology_Cancer_Analysis/DESeq2_results.csv"

data = pd.read_csv(file_path, index_col=0)

print("Dataset shape:", data.shape)
print("\nFirst five rows:")
print(data.head())
# Filter significant genes
significant_genes = data[
    data["padj"].notna() & (data["padj"] < 0.05)
].copy()

print("\nTotal genes:", len(data))
print("Significant genes:", len(significant_genes))

# Count upregulated and downregulated genes
upregulated = (significant_genes["log2FoldChange"] > 0).sum()
downregulated = (significant_genes["log2FoldChange"] < 0).sum()

print("Upregulated genes:", upregulated)
print("Downregulated genes:", downregulated)
# Calculate average absolute fold change
average_change = np.mean(
    np.abs(significant_genes["log2FoldChange"])
)

print("\nAverage absolute log2 fold change:", average_change)
# Separate upregulated and downregulated genes
up = significant_genes.loc[
    significant_genes["log2FoldChange"] > 0,
    "log2FoldChange"
]

down = significant_genes.loc[
    significant_genes["log2FoldChange"] < 0,
    "log2FoldChange"
]

# Spearman correlation: mean expression vs fold-change magnitude
valid = data[
    data["baseMean"].notna()
    & data["log2FoldChange"].notna()
].copy()

correlation = stats.spearmanr(
    valid["baseMean"],
    np.abs(valid["log2FoldChange"])
)

print("\nSpearman correlation")
print("Correlation coefficient:", correlation.statistic)
print("P-value:", correlation.pvalue)
