from pathlib import Path

src = Path("outfile.ssposcar")
dst = Path("infile.ssposcar")

lines = src.read_text().splitlines()

scale = float(lines[1].strip())
vectors = []

for i in range(2, 5):
    vec = [float(x) for x in lines[i].split()]
    vectors.append([x * scale for x in vec])

lines[1] = "  1.0000000000000000"

for i in range(3):
    lines[i + 2] = "  " + "  ".join(f"{x:.16f}" for x in vectors[i])

dst.write_text("\n".join(lines) + "\n")

print("Created infile.ssposcar with scale factor 1.0")
print("Physical lattice vectors (angstrom):")
for v in vectors:
    print(v)
