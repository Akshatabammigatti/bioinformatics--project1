# CD154 WT and Mutant Sequence Analysis Using Python and Biopython

## 1. Project Overview

This project focuses on the bioinformatics analysis and comparative characterisation of wild-type (WT) and mutant CD154 (CD40 ligand) protein sequences. Sanger sequencing data and reference sequences were processed using Python and Biopython to examine sequence variations and evaluate selected physicochemical properties of the corresponding protein regions.

The project also demonstrates the use of Git and GitHub for version control and Amazon S3 for cloud-based storage of bioinformatics data and analysis outputs.

## 2. Project Objectives

- Process forward and reverse Sanger sequencing chromatogram files.
- Assess sequencing quality and obtain nucleotide sequence information.
- Compare WT and mutant CD154 sequences against the reference sequence.
- Translate nucleotide sequences into protein sequences.
- Analyse physicochemical properties of WT and mutant protein regions.
- Generate comparative reports and scientific visualisations.
- Maintain project files using GitHub and Amazon S3.

## 3. Tools and Technologies

| Tool             | Purpose                                  |
| ---------------- | ---------------------------------------- |
| Python 3.15      | Programming and analysis                 |
| Biopython        | Sequence processing and protein analysis |
| ExPASy ProtParam | Physicochemical property calculations    |
| Matplotlib       | Data visualisation                       |
| Git              | Version control                          |
| GitHub           | Code repository and documentation        |
| Amazon S3        | Cloud storage                            |

## 4. Project Directory Structure

```text
DNA_Protein_ExPASy_Project/
│
├── input_data/
│   ├── Sanger AB1 files
│   ├── WT reference FASTA
│   └── Mutant FASTA sequences
│
├── scripts/
│   ├── assemble_reads.py
│   ├── biopython_translation.py
│   ├── chromatogram_forward.py
│   ├── compare_WT_mutant.py
│   ├── find_cds_frame.py
│   ├── mismatch_report.py
│   ├── prepare_expasy.py
│   ├── protein_analysis.py
│   └── translate_dna.py
│
├── results/
│   ├── WT_protein_analysis.txt
│   ├── K141V_protein_analysis.txt
│   └── WT_vs_K141V_comparison.csv
│
├── figures/
│   ├── Figure_1.png
│   ├── Figure_2.png
│   ├── forward_chromatogram.png
│   └── WT_vs_K141V_comparison.png
│
├── documentation/
│   ├── Project_Workflow.md
│   └── Project_Architecture.md
│
├── .gitignore
└── README.md
```

## 5. Sanger Sequencing Data

Forward and reverse Sanger sequencing chromatograms in AB1 format were used as input data. The chromatograms were processed using Biopython to examine sequencing quality and obtain nucleotide sequence information.

The WT CD154 reference extracellular domain comprises **214 amino acids**, corresponding to full-length CD154 residues 47–260.

For comparative protein characterisation, a corresponding **214-amino-acid region** was used for WT and mutant sequence analysis. The shorter comparison sequence was prepared by excluding the non-comparable terminal region and removing the C-terminal purification tag from the mutant sequence, as applicable.

## 6. Mutation Numbering

Mutation positions were interpreted using full-length CD154 numbering.

For the reference fragment beginning at residue 47:

**Fragment position = Full-length residue position − 47 + 1**

For example, full-length residue 141 corresponds to position 95 in the reference fragment.

## 7. Bioinformatics Workflow

1. Import forward and reverse AB1 chromatogram files.
2. Examine chromatogram quality and nucleotide sequence information.
3. Process and compare sequences with the WT reference.
4. Identify the corresponding protein-coding regions.
5. Translate nucleotide sequences into amino acid sequences.
6. Prepare corresponding WT and mutant protein regions for comparison.
7. Calculate physicochemical properties using Biopython ProtParam.
8. Generate comparative tables, CSV reports, and visualisations.
9. Store project code, results, and documentation on GitHub and Amazon S3.

## 8. Comparative Protein Analysis

The WT and mutant protein regions were analysed using Biopython. The comparison included:

- Protein sequence length
- Molecular weight
- Theoretical isoelectric point (pI)
- Instability index
- GRAVY (Grand Average of Hydropathicity)
- Aliphatic index
- Aromaticity
- Amino acid composition

## 9. Physicochemical Analysis Results

The WT and K141V corresponding 214-amino-acid protein regions were compared using calculated physicochemical properties.

| Property          |          WT |       K141V |
| ----------------- | ----------: | ----------: |
| Length            |      214 aa |      214 aa |
| Molecular weight  | 19518.93 Da | 19489.89 Da |
| Theoretical pI    |        8.52 |        7.78 |
| Instability index |       42.74 |       42.57 |
| GRAVY             |     -0.3575 |     -0.3109 |
| Aliphatic index   |       82.30 |       83.97 |
| Aromaticity       |      0.0862 |      0.0862 |

These values represent theoretical sequence-based calculations and provide a comparative physicochemical profile of the analysed protein regions.

## 10. Validation

The sequence analysis included examination of Sanger sequencing chromatograms and comparison with the WT CD154 reference. The identified K141V substitution was confirmed through Sanger sequencing.

## 11. Conclusion

This project demonstrates a Python-based workflow for processing Sanger sequencing data, comparing WT and mutant CD154 sequences, and characterising protein physicochemical properties. The integration of Biopython, GitHub, and Amazon S3 provides an organised approach to bioinformatics data processing, version control, and cloud storage.
