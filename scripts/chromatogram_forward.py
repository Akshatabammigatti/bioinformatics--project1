from Bio import SeqIO
import matplotlib.pyplot as plt

# Read forward AB1 file
record = SeqIO.read(
    "1st_BASE_4231957_Mutnat_K142V_cloning_m_CD154_forward__primer.ab1",
    "abi"
)

# Extract raw chromatogram data
data = record.annotations["abif_raw"]

# Extract DNA sequence and base positions
sequence = str(record.seq)
base_positions = data["PLOC2"]

# Extract four fluorescence traces
A = data["DATA9"]
C = data["DATA10"]
G = data["DATA11"]
T = data["DATA12"]

# Select region around mismatches
start_base = 580
end_base = 605

start_point = base_positions[start_base - 1]
end_point = base_positions[end_base - 1]

# Create chromatogram
plt.figure(figsize=(16, 5))

plt.plot(range(start_point, end_point + 1),
         A[start_point:end_point + 1], label="A")

plt.plot(range(start_point, end_point + 1),
         C[start_point:end_point + 1], label="C")

plt.plot(range(start_point, end_point + 1),
         G[start_point:end_point + 1], label="G")

plt.plot(range(start_point, end_point + 1),
         T[start_point:end_point + 1], label="T")

# Mark called bases
for i in range(start_base - 1, end_base):
    plt.axvline(base_positions[i], alpha=0.2)

    plt.text(
        base_positions[i],
        800,
        f"{i+1}:{sequence[i]}",
        rotation=90,
        fontsize=8,
        va="top"
    )

plt.ylim(0, 900)

plt.title("Forward Sanger Chromatogram: Bases 570–615")
plt.xlabel("Chromatogram measurement position")
plt.ylabel("Fluorescence intensity")
plt.legend()
plt.tight_layout()

plt.savefig("forward_chromatogram.png", dpi=300)
plt.show()

print("Chromatogram saved as forward_chromatogram.png")