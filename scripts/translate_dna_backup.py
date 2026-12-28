
# Mini Bioinformatics Project
# DNA to Protein Translation

dna_sequence = "ATGGCTTAA"

print("DNA Sequence:", dna_sequence)
print("Sequence Length:", len(dna_sequence))

# DNA codon table (standard genetic code)
codon_table = {
    "ATG": "M",
    "GCT": "A",
    "TAA": "*"
}

protein = ""

for i in range(0, len(dna_sequence) - 2, 3):
    codon = dna_sequence[i:i + 3]
    amino_acid = codon_table.get(codon, "?")
    protein += amino_acid

print("Protein Sequence:", protein)
