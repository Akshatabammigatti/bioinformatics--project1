
from Bio import SeqIO
from Bio.Seq import Seq
from Bio.Align import PairwiseAligner

# Load experimental consensus DNA
dna = SeqIO.read("CD154_overlap_consensus.fasta", "fasta").seq

# Load wild-type CD154 protein reference
reference = SeqIO.read("WT_CD154.fasta", "fasta").seq

# Configure protein sequence alignment
aligner = PairwiseAligner()
aligner.mode = "local"
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -5
aligner.extend_gap_score = -0.5

results = []

# Check forward and reverse-complement DNA
for strand_name, strand in [
    ("Forward", dna),
    ("Reverse complement", dna.reverse_complement())
]:

    # Check all three reading frames
    for frame in range(3):

        protein = strand[frame:].translate()

        alignment = aligner.align(reference, protein)[0]

        coordinates = alignment.coordinates
        covered = []

        for i in range(len(coordinates[0]) - 1):
            r1, r2 = coordinates[0][i:i+2]
            p1, p2 = coordinates[1][i:i+2]

            if r2 > r1 and p2 > p1 and (r2-r1) == (p2-p1):
                covered.extend(range(r1, r2))

        results.append((
            alignment.score,
            strand_name,
            frame + 1,
            protein,
            sorted(set(covered))
        ))

# Select the best matching reading frame
results.sort(key=lambda x: x[0], reverse=True)

score, strand, frame, protein, covered = results[0]

print("BEST MATCHING READING FRAME")
print("---------------------------")
print("DNA orientation:", strand)
print("Reading frame:", frame)
print("Alignment score:", score)

if covered:
    print("Reference amino acid coverage:",
          min(covered) + 1, "to", max(covered) + 1)

    print("Is reference position 96 covered:",
          95 in covered)
else:
    print("No matching reference region detected.")

print("\nTop three reading-frame scores:")
for result in results[:3]:
    print(result[1], "Frame", result[2],
          "Score:", result[0])
