import numpy as np
import matplotlib.pyplot as plt
import sys
import os

# --- CONFIGURATION: ENTER YOUR FILENAMES HERE ---
# Make sure these files are in the same folder as this script!
filename_A = "ins1.fasta"
filename_B = "ins2.fasta"
# ------------------------------------------------

def read_fasta(filename):
    """Reads a FASTA file and returns the sequence string."""
    sequence = ""
    try:
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                # Skip header lines (>) and empty lines
                if not line.startswith(">") and line:
                    sequence += line
    except FileNotFoundError:
        print(f"Error: Could not find '{filename}'. Check the spelling!")
        sys.exit(1)
    return sequence

def dotplot_window(s1, s2, window=10):
    """Calculates the dot plot matrix using a sliding window."""
    rows = len(s1) - window + 1
    cols = len(s2) - window + 1
    matrix = np.zeros((rows, cols))
    
    print(f"Comparing sequences...")
    print(f"Seq A: {len(s1)} bp")
    print(f"Seq B: {len(s2)} bp")
    
    # Fill Matrix
    for i in range(rows):
        for j in range(cols):
            # Compare the chunk of 10 bases
            chunk1 = s1[i : i+window]
            chunk2 = s2[j : j+window]
            
            if chunk1 == chunk2:
                matrix[i][j] = 1
                
    return matrix

if __name__ == "__main__":
    # 1. Read the files you defined at the top
    seq1 = read_fasta(filename_A)
    seq2 = read_fasta(filename_B)

    # 2. Process (Window size of 10 bases is standard for genes)
    window_size = 10
    matrix = dotplot_window(seq1, seq2, window=window_size)

    # 3. Plot
    plt.figure(figsize=(10, 10))
    # 'Greys' map: 0=White, 1=Black
    plt.imshow(matrix, cmap='Greys', interpolation='nearest')
    
    # Label the axes with the filenames
    plt.xlabel(f"{filename_B} ({len(seq2)} bp)")
    plt.ylabel(f"{filename_A} ({len(seq1)} bp)")
    plt.title(f"Dot Plot Alignment (Window={window_size})")
    
    output_file = "dotplot_result.png"
    plt.savefig(output_file)
    print(f"SUCCESS: Plot saved as '{output_file}'. Open it to see the alignment!")
    plt.show()