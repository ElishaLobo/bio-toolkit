def reverse_complement(dna: str) -> str:
    pairs = {"A": "T", "T": "A", "C": "G", "G": "C"}
    result = ""

    for letter in dna.upper():
        if letter not in pairs:
            raise ValueError("invalid DNA sequence")
            
        result += pairs[letter]
    return result[::-1]

def gc_content(dna: str) -> float:
    dna= dna.upper()
    if len(dna)==0:
        raise ValueError ("Empty sequence")
    count=0
    for l in dna:
        if l in "GC":
            count += 1
    return round((count / len(dna)) * 100, 1)

def split_codons(dna: str) -> list[str]:
    x = []
    for i in range(0, len(dna) - len(dna) % 3, 3): # learn this formula for stop: len(dna) - len(dna) % 3
        x.append(dna[i:i + 3])
    return x