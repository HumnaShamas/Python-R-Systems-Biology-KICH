# Python and R Workflows in Systems Biology

## Project Overview

This project demonstrates an integrated computational workflow using Python and R for systems biology research. RNA-sequencing data from The Cancer Genome Atlas Kidney Chromophobe (TCGA-KICH) project were analyzed to investigate gene expression differences between tumor and normal kidney tissue.

## Research Objectives

- Analyze RNA-seq gene expression data.
- Identify differentially expressed genes using DESeq2.
- Visualize expression patterns using PCA and volcano plots.
- Perform Gene Ontology Biological Process enrichment analysis.
- Apply Python for additional quantitative and statistical analysis.

## Dataset

**Source:** The Cancer Genome Atlas (TCGA-KICH)

- Primary Tumor samples: 66
- Solid Tissue Normal samples: 25
- Total samples: 91
- Gene features: 63,856

## Tools and Technologies

**R and Bioconductor:** recount3, DESeq2, clusterProfiler, org.Hs.eg.db, EnhancedVolcano, ggplot2.

**Python:** pandas, NumPy, SciPy.

**Documentation:** Google Colab and Jupyter Notebook.

## Key Findings

- 22,985 statistically significant differentially expressed genes.
- 11,405 upregulated genes.
- 11,580 downregulated genes.
- 133 enriched GO Biological Process terms.
- Average absolute log2 fold change: approximately 1.47.
- Spearman correlation: 0.0467.

## Repository Contents

- `KICH_Systems_Biology_Analysis.ipynb` — Research notebook.
- `kich_analysis.py` — Python quantitative analysis script.
- `Figures/` — PCA, volcano plot, and GO enrichment visualizations.
- ## Repository Contents

- [Research Notebook (IPYNB)](KICH_Systems_Biology_Analysis.ipynb)
- [Research Notebook (PDF)](KICH_Systems_Biology_Analysis.pdf)
- [Python Analysis Script](kich_analysis.py)
- [Research Figures](Figures/)

## Reproducibility

The R analysis was performed using R/Bioconductor, while the Python analysis was performed in Ubuntu through WSL. Google Colab was used to document the workflow.

## Important Note

This project is an exploratory computational analysis. The identified differentially expressed genes are not clinically validated biomarkers and require further independent validation.

## Author

**Humna Shamas**

BS Bioinformatics and Biotechnology  
Government College University Faisalabad (GCUF)
## Data Source

[The Cancer Genome Atlas (TCGA)](https://www.cancer.gov/ccg/research/genome-sequencing/tcga)
## Research Results and Visualizations

### 1. Principal Component Analysis (PCA)
![PCA Plot](Figures/PCA%20plot..png)
### 2. Differential Gene Expression Analysis
![Volcano Plot](Figures/Volcano%20Plot.png)

### 3. Gene Ontology Biological Process Enrichment
![GO Enrichment Plot](Figures/GO%20Enrichment%20plot.png)
