# DNA to Protein Translation using Biopython

from Bio.Seq import Seq

# Example DNA sequence
dna_sequence = Seq("ATGGCTTAA")

# Display DNA sequence
print("DNA Sequence:", dna_sequence)

# Calculate DNA length
print("DNA Length:", len(dna_sequence))

# Translate DNA into protein
protein_sequence = dna_sequence.translate()

# Display protein sequence
print("Protein Sequence:", protein_sequence)