# Genomic DotPlot Generator

##  Project Overview
This tool visualizes sequence similarities between two DNA sequences (FASTA format) using the **Dot Plot method**. It implements a **Sliding Window algorithm** to filter out background noise, allowing for the clear identification of:
* Conserved regions (Diagonal lines)
* Insertions/Deletions (Breaks and shifts)
* Repeats (Parallel diagonals)

##  Key Features
* **Custom FASTA Parser:** Reads raw sequence files without external bioinformatics libraries.
* **Sliding Window Algorithm:** Uses a configurable window (default: 10bp) to reduce random noise in large genomic comparisons.
* **Matrix Visualization:** Generates high-resolution heatmaps using `matplotlib` and `numpy`.

##  Tech Stack
* **Language:** Python 3.x
* **Libraries:** `numpy` (Matrix operations), `matplotlib` (Visualization)

##  Sample Output
![Dot Plot Example](dotplot_result.png)
*Visualizing an alignment with a 10bp sliding window.*

##  How to Run
1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
2.  Edit `dotplot.py` to point to your FASTA files.
3.  Run the script:
    ```bash
    python dotplot.py
    ```


**Somtirtha Patra**
*M.Sc. Bioinformatics Student @ Pondicherry University*