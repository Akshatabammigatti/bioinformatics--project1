\# Project Workflow Documentation



\## 1. Project Title



\*\*Bioinformatics Analysis of CD154 K141V Mutation Using Python and Biopython\*\*



\## 2. Project Overview



This project implements a Python-based bioinformatics workflow to analyse the K141V mutation in the CD154 (CD40 ligand) protein.



The workflow uses Sanger sequencing data, nucleotide and protein FASTA sequences, and computational protein analysis tools to compare wild-type (WT) CD154 with the K141V mutant.



The project also incorporates GitHub for version control and Amazon S3 for cloud-based storage of project data and analysis outputs.



\## 3. Tools and Technologies



| Technology | Application |

|---|---|

| Python 3.15 | Programming and analysis |

| Biopython 1.88 | Sequence processing and protein analysis |

| Matplotlib 3.11.2 | Data visualisation |

| ExPASy ProtParam | Protein property analysis |

| Git | Version control |

| GitHub | Source code hosting |

| Amazon S3 | Cloud storage |

| AWS Management Console | S3 bucket management |



\## 4. Input Data



The project uses the following input files:



\- Forward Sanger sequencing chromatogram (AB1).

\- Reverse Sanger sequencing chromatogram (AB1).

\- WT CD154 reference sequence (FASTA).

\- K141V mutant CD154 sequence (FASTA).

\- WT aligned protein region (FASTA).

\- K141V protein sequence without the C-terminal tag (FASTA).



The WT and mutant protein sequences used for comparative analysis contain 174 amino acids each.



\## 5. Bioinformatics Workflow



\### Step 1: Sanger Sequencing Data Processing



Forward and reverse Sanger sequencing chromatograms were processed using Biopython.



Sequence information and quality statistics were obtained from the AB1 files.



\### Step 2: Reference Sequence Preparation



The WT CD154 reference sequence was prepared in FASTA format.



The corresponding WT protein region was extracted for comparison with the mutant sequence.



\### Step 3: Mutation Analysis



The K141V mutation was analysed using full-length CD154 residue numbering.



The mutation corresponds to position 95 in the reference fragment spanning residues 47–260.



The amino acid substitution is:



\- Wild type: Lysine (K)

\- Mutant: Valine (V)



\### Step 4: Protein Sequence Preparation



The mutant sequence was processed to remove the C-terminal LEHHHHHH tag.



The resulting 174-amino-acid mutant sequence was compared with the corresponding 174-amino-acid WT region.



\### Step 5: Protein Physicochemical Analysis



Biopython ProteinAnalysis was used to calculate:



\- Molecular weight

\- Theoretical isoelectric point (pI)

\- Instability index

\- Aliphatic index

\- GRAVY

\- Aromaticity

\- Amino acid composition



\### Step 6: Comparative Analysis



The physicochemical properties of WT and K141V proteins were compared using a Python script.



The comparison results were exported as a CSV file, and graphical visualisation was generated using Matplotlib.



\## 6. Comparative Analysis Results



| Property | WT CD154 | K141V |

|---|---:|---:|

| Protein length | 174 aa | 174 aa |

| Molecular weight | 19518.93 Da | 19489.89 Da |

| Theoretical pI | 8.52 | 7.78 |

| Instability index | 42.74 | 42.57 |

| Aliphatic index | 82.30 | 83.97 |

| GRAVY | -0.3575 | -0.3109 |

| Aromaticity | 0.0862 | 0.0862 |



\## 7. Project Output Files



The analysis generates the following outputs:



| Output file | Description |

|---|---|

| `WT\_protein\_analysis.txt` | WT protein analysis |

| `K141V\_protein\_analysis.txt` | Mutant protein analysis |

| `WT\_vs\_K141V\_comparison.csv` | Comparative physicochemical results |

| `WT\_vs\_K141V\_comparison.png` | Comparative property graph |

| `biopython\_translation.txt` | Protein translation output |

| `Figure\_1.png` | Previously generated analysis figure |

| `Figure\_2.png` | Previously generated analysis figure |

| `forward\_chromatogram.png` | Forward sequencing chromatogram |



\## 8. Version Control and Cloud Storage



\### Git and GitHub



Git was used to initialise and manage the project repository.



GitHub hosts the version-controlled project files and Python scripts.



\### Amazon S3



An Amazon S3 bucket was created for cloud storage.



The following project folders were uploaded:



\- `input\_data`

\- `scripts`

\- `results`

\- `figures`



The S3 bucket is configured with public access blocked.



\## 9. Conclusion



This project demonstrates an integrated bioinformatics workflow using Python, Biopython, Matplotlib, GitHub and Amazon S3.



It combines Sanger sequencing data processing, protein sequence comparison, physicochemical characterisation, data visualisation, version control and cloud storage within an organised project structure.

