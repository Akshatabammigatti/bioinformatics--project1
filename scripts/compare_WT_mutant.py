from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis
import csv
import matplotlib.pyplot as plt

# Load protein sequences
wt = str(SeqIO.read("input_data/WT_CD154_aligned_region.fasta", "fasta").seq)
mutant = str(SeqIO.read("input_data/K141V_CD154_no_tag.fasta", "fasta").seq)

# Analyse proteins
proteins = {
    "WT CD154": ProteinAnalysis(wt),
    "K141V": ProteinAnalysis(mutant)
}

# Calculate properties
results = {}

for name, analysis in proteins.items():
    results[name] = {
        "Length": len(analysis.sequence),
        "Molecular Weight": analysis.molecular_weight(),
        "Theoretical pI": analysis.isoelectric_point(),
        "Instability Index": analysis.instability_index(),
        "GRAVY": analysis.gravy(),
        "Aromaticity": analysis.aromaticity()
    }

    composition = analysis.count_amino_acids()
    results[name]["Aliphatic Index"] = (
        composition["A"] / len(analysis.sequence) * 100
        + 2.9 * composition["V"] / len(analysis.sequence) * 100
        + 3.9 * (composition["I"] + composition["L"])
        / len(analysis.sequence) * 100
    )

# Save comparison table
with open("results/WT_vs_K141V_comparison.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Property", "WT CD154", "K141V"])

    for property_name in results["WT CD154"]:
        writer.writerow([
            property_name,
            results["WT CD154"][property_name],
            results["K141V"][property_name]
        ])

# Print comparison
print("\nWT vs K141V COMPARISON")
print("=" * 55)

for property_name in results["WT CD154"]:
    print(
        f"{property_name}: "
        f"WT = {results['WT CD154'][property_name]:.4f}, "
        f"K141V = {results['K141V'][property_name]:.4f}"
    )

# Generate comparison graph
properties = [
    "Molecular Weight",
    "Theoretical pI",
    "Instability Index",
    "Aliphatic Index",
    "GRAVY"
]

fig, axes = plt.subplots(2, 3, figsize=(13, 8))
axes = axes.flatten()

for i, prop in enumerate(properties):
    values = [
        results["WT CD154"][prop],
        results["K141V"][prop]
    ]

    axes[i].bar(["WT", "K141V"], values)
    axes[i].set_title(prop)
    axes[i].set_ylabel("Value")

axes[5].axis("off")

plt.tight_layout()
plt.savefig("figures/WT_vs_K141V_comparison.png", dpi=300)
plt.show()

print("\nComparison table saved successfully.")
print("Comparison graph saved successfully.")