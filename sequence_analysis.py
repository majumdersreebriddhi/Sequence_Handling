
import sys
from collections import Counter

def read_fasta(filename):
    sequences = []
    header = None
    sequence = ""

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if header is not None:
                    sequences.append((header, sequence))

                header = line[1:]
                sequence = ""
            else:
                if header is None:
                    raise ValueError("Invalid FASTA format")
                sequence += line.upper()

        if header is not None:
            sequences.append((header, sequence))

    return sequences


def analyze_fasta(filename):
    sequences = read_fasta(filename)

    if not sequences:
        raise ValueError("No sequences found")

    for header, sequence in sequences:
        counts = Counter(sequence)
        length = len(sequence)

        gc = counts["G"] + counts["C"]
        gc_content = (gc / length * 100) if length else 0

        print("\nSequence:", header)
        print("Length:", length)
        print("A:", counts["A"], "T:", counts["T"],
              "G:", counts["G"], "C:", counts["C"])
        print("GC Content:", round(gc_content, 2), "%")
        print("Composition:", dict(counts))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python sequence_analysis.py filename.fasta")
        sys.exit(1)

    analyze_fasta(sys.argv[1])
