# Sequence Handling – Bioinformatics Task 01

## Project Description
This project is a simple Python-based bioinformatics tool that reads DNA sequences from a FASTA file and reports their basic properties.

## Objectives
- Read FASTA files automatically.
- Calculate DNA sequence length.
- Count A, T, G and C nucleotides.
- Calculate GC content.
- Report nucleotide composition.

## Dataset
- Source: NCBI Nucleotide Database
- Organism: Enterobacteria phage lambda
- Accession: NC_001416.1
- File: sample.fasta

## Files Included
1. `sequence_analysis.py` – Python analysis script.
2. `sample.fasta` – Public DNA sequence dataset.
3. `output.txt` – Analysis results.

## How to Run

Make sure Python 3 is installed.

Run this command:

```bash
python sequence_analysis.py sample.fasta
```

To save the results:

```bash
python sequence_analysis.py sample.fasta > output.txt
```

## Results

| Property | Result |
|---|---:|
| Sequence Length | 48,502 |
| Adenine (A) | 12,334 |
| Thymine (T) | 11,986 |
| Guanine (G) | 12,820 |
| Cytosine (C) | 11,362 |
| GC Content | 49.86% |

## Conclusion
The program successfully reads a public FASTA sequence file and calculates its length, nucleotide composition and GC content automatically.

## Tools Used
- Python 3
- Google Colab
- GitHub
- NCBI Database

**Project:** UpStartInterns Bioinformatics – Task 01: Sequence Handling
