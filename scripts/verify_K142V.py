
from Bio import SeqIO
from Bio.Seq import Seq
from Bio.Align import PairwiseAligner

# Load DNA consensus
dna = SeqIO.read("CD154_overlap_consensus.fasta", "fasta").seq

# Load wild-type protein
wt = SeqIO.read("WT_CD154.fasta", "fasta").seq

# Correct reading frame identified earlier
coding_dna = dna[1:]

# Remove incomplete terminal codon
coding_dna = coding_dna[:len(coding_dna) // 3 * 3]

# Translate DNA
mutant_protein = coding_dna.translate()

# Align experimental protein with WT
aligner = PairwiseAligner()
aligner.mode = "local"
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -5
aligner.extend_gap_score = -0.5

alignment = aligner.align(wt, mutant_protein)[0]

print("PROTEIN COMPARISON")
print("------------------")
print("Wild-type length:", len(wt))
print("Experimental translated length:", len(mutant_protein))
print("Alignment score:", alignment.score)

# Inspect reference position 96
coordinates = alignment.coordinates

for i in range(len(coordinates[0]) - 1):
    r1, r2 = coordinates[0][i:i+2]
    p1, p2 = coordinates[1][i:i+2]

    if r1 <= 94 < r2 and (r2-r1) == (p2-p1):
        mutant_position = p1 + (95-r1)
        print("\nMutation verification:")
        print("Reference position:", 95)
        print("Wild-type amino acid:", wt[95])
        print("Experimental amino acid:", mutant_protein[mutant_position])
        print("Experimental position:", mutant_position + 1)
        break
else:
    print("\nPosition 96 could not be mapped reliably.")
