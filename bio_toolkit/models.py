class DnaSeq:
    def __init__(self, seq: str) -> None:
        seq = seq.upper()
        if seq == "" or any(ch not in "ACGT" for ch in seq):
            raise ValueError("invalid DNA sequence")
        self.seq = seq

    def __len__(self) -> int:
        return len(self.seq)

    def gc_content(self) -> float:
        gc = self.seq.count("G") + self.seq.count("C")
        return round(100 * gc / len(self.seq), 1)

    def reverse_complement(self) -> "DnaSeq":
        pairs = {"A": "T", "T": "A", "C": "G", "G": "C"}
        return DnaSeq("".join(pairs[ch] for ch in reversed(self.seq)))