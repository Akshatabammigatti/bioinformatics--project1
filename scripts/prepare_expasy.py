from Bio import SeqIO

# Read the original FASTA files
wt = str(SeqIO.read("WT_CD154.fasta", "fasta").seq)
mutant = str(SeqIO.read("K141V_CD154.fasta", "fasta").seq)

# Remove the C-terminal LEHHHHHH tag
if mutant.endswith("LEHHHHHH"):
    mutant = mutant[:-8]

# Extract the matching WT region (174 amino acids)
wt_region = wt[40:]

# Save both sequences
with open("WT_CD154_aligned_region.fasta", "w") as f:
    f.write(">WT_CD154_aligned_region\n")
    f.write(wt_region + "\n")

with open("K141V_CD154_no_tag.fasta", "w") as f:
    f.write(">K141V_CD154_no_tag\n")
    f.write(mutant + "\n")

print("WT region length:", len(wt_region))
print("Mutant region length:", len(mutant))
print("Files prepared successfully.")