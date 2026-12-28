from Bio import SeqIO
from Bio.Align import PairwiseAligner

# Read original sequencing files
forward_record = SeqIO.read(
    "1st_BASE_4231957_Mutnat_K142V_cloning_m_CD154_forward__primer.ab1",
    "abi"
)

reverse_record = SeqIO.read(
    "1st_BASE_4231958_Mutnat_K142V_cloning_m_CD154_reverse__primer.ab1",
    "abi"
)

# Extract DNA sequences
forward = str(forward_record.seq)
reverse_original = str(reverse_record.seq)

# Convert reverse read into forward orientation
reverse = str(reverse_record.seq.reverse_complement())

# Extract quality scores
forward_quality = forward_record.letter_annotations["phred_quality"]
reverse_quality = reverse_record.letter_annotations["phred_quality"]

# Reverse the quality scores to match reverse-complement orientation
reverse_quality_rc = reverse_quality[::-1]

# Configure local alignment
aligner = PairwiseAligner()
aligner.mode = "local"
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -5
aligner.extend_gap_score = -0.5

alignment = aligner.align(forward, reverse)[0]

print("Alignment score:", alignment.score)
print("\nMISMATCH REPORT")

coordinates = alignment.coordinates

for block in range(len(coordinates[0]) - 1):

    f_start = coordinates[0][block]
    f_end = coordinates[0][block + 1]

    r_start = coordinates[1][block]
    r_end = coordinates[1][block + 1]

    f_step = f_end - f_start
    r_step = r_end - r_start

    # Compare positions only when both sequences advance equally
    if f_step == r_step and f_step > 0:

        for offset in range(f_step):

            fi = f_start + offset
            ri = r_start + offset

            if forward[fi] != reverse[ri]:

                print(
                    "Forward position:", fi + 1,
                    "| Forward base:", forward[fi],
                    "| Reverse-complement base:", reverse[ri],
                    "| Forward Q:", forward_quality[fi],
                    "| Reverse Q:", reverse_quality_rc[ri]
                )