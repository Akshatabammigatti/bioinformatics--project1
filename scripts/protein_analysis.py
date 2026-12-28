
from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis

# Load mutant protein FASTA file
record = SeqIO.read("input_data/K141V_CD154_no_tag.fasta", "fasta")
sequence = str(record.seq).upper()

# Analyse protein
analysis = ProteinAnalysis(sequence)

# Calculate amino acid composition
composition = analysis.count_amino_acids()

# Calculate aliphatic index
total = len(sequence)
aliphatic_index = (
    (composition["A"] / total * 100)
    + 2.9 * (composition["V"] / total * 100)
    + 3.9 * (
        (composition["I"] + composition["L"]) / total * 100
    )
)

# Display results
print("K141V CD154 PROTEIN ANALYSIS")
print("=" * 40)

print("Protein ID:", record.id)
print("Sequence length:", total, "amino acids")

print("\nPHYSICOCHEMICAL PROPERTIES")
print("-" * 40)

print("Molecular weight:", round(analysis.molecular_weight(), 2), "Da")
print("Theoretical pI:", round(analysis.isoelectric_point(), 2))
print("Instability index:", round(analysis.instability_index(), 2))
print("Aliphatic index:", round(aliphatic_index, 2))
print("GRAVY:", round(analysis.gravy(), 4))
print("Aromaticity:", round(analysis.aromaticity(), 4))

print("\nAMINO ACID COMPOSITION")
print("-" * 40)

for amino_acid, count in sorted(composition.items()):
    print(amino_acid, ":", count)

print("\nAnalysis completed successfully.")
# Save analysis output
with open("results/K141V_protein_analysis.txt", "w") as file:
    file.write("K141V CD154 PROTEIN ANALYSIS\n")
    file.write("=" * 40 + "\n")
    file.write(f"Protein length: {total} amino acids\n")
    file.write(f"Molecular weight: {analysis.molecular_weight():.2f} Da\n")
    file.write(f"Theoretical pI: {analysis.isoelectric_point():.2f}\n")
    file.write(f"Instability index: {analysis.instability_index():.2f}\n")
    file.write(f"Aliphatic index: {aliphatic_index:.2f}\n")
    file.write(f"GRAVY: {analysis.gravy():.4f}\n")
    file.write(f"Aromaticity: {analysis.aromaticity():.4f}\n")

    file.write("\nAMINO ACID COMPOSITION\n")
    for amino_acid, count in sorted(composition.items()):
        file.write(f"{amino_acid}: {count}\n")

print("Results saved to results/K141V_protein_analysis.txt")
