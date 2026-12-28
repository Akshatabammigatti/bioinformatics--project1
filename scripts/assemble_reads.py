
from Bio import SeqIO
from Bio.Align import PairwiseAligner
from Bio.Seq import Seq

# Read the original Sanger sequencing files
forward_record = SeqIO.read(
    "1st_BASE_4231957_Mutnat_K142V_cloning_m_CD154_forward__primer.ab1",
    "abi"
)

reverse_record = SeqIO.read(
    "1st_BASE_4231958_Mutnat_K142V_cloning_m_CD154_reverse__primer.ab1",
    "abi"
)

# Extract DNA sequences
forward = str(forward_record.seq).upper()
reverse = str(reverse_record.seq.reverse_complement()).upper()

# Reverse quality scores to match reverse-complement orientation
forward_quality = forward_record.letter_annotations["phred_quality"]
reverse_quality = reverse_record.letter_annotations["phred_quality"][::-1]

# Configure sequence alignment
aligner = PairwiseAligner()
aligner.mode = "local"
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -5
aligner.extend_gap_score = -0.5

alignment = aligner.align(forward, reverse)[0]

# Build consensus from aligned positions
consensus = []
forward_positions = []
reverse_positions = []

coordinates = alignment.coordinates

for block in range(len(coordinates[0]) - 1):

    f_start = coordinates[0][block]
    f_end = coordinates[0][block + 1]

    r_start = coordinates[1][block]
    r_end = coordinates[1][block + 1]

    f_step = f_end - f_start
    r_step = r_end - r_start

    if f_step == r_step and f_step > 0:

        for offset in range(f_step):

            fi = f_start + offset
            ri = r_start + offset

            f_base = forward[fi]
            r_base = reverse[ri]

            f_quality = forward_quality[fi]
            r_quality = reverse_quality[ri]

            if f_base == r_base:
                chosen_base = f_base

            elif f_quality > r_quality:
                chosen_base = f_base

            elif r_quality > f_quality:
                chosen_base = r_base

            else:
                chosen_base = "N"

            consensus.append(chosen_base)
            forward_positions.append(fi + 1)
            reverse_positions.append(ri + 1)

consensus_sequence = "".join(consensus)

# Save consensus sequence
with open("CD154_overlap_consensus.fasta", "w") as output:
    output.write(">CD154_K142V_experimental_overlap_consensus\n")

    for i in range(0, len(consensus_sequence), 60):
        output.write(consensus_sequence[i:i+60] + "\n")

print("CONSENSUS ASSEMBLY REPORT")
print("-------------------------")
print("Alignment score:", alignment.score)
print("Consensus length:", len(consensus_sequence))
print("Forward read length:", len(forward))
print("Reverse read length:", len(reverse))
print("Identical positions:", sum(
    forward[fi - 1] == reverse[ri - 1]
    for fi, ri in zip(forward_positions, reverse_positions)
))
print("Consensus file: CD154_overlap_consensus.fasta")
print("First 60 bases:", consensus_sequence[:60])
