
def transcribe(dna):
    transcription = {
        'A': 'U',
        'T': 'A',
        'G': 'C',
        'C': 'G'
    }

    mrna = ''.join(transcription[base] for base in dna)
    return mrna

def translate(mrna):
    genetic_code = {
        'UUU': 'Phe', 'UUC': 'Phe',
        'UUA': 'Leu', 'UUG': 'Leu',
        'UCU': 'Ser', 'UCC': 'Ser',
        'UCA': 'Ser', 'UCG': 'Ser',
        'UAU': 'Tyr', 'UAC': 'Tyr',
        'UAA': 'Stop', 'UAG': 'Stop',
        'UGU': 'Cys', 'UGC': 'Cys',
        'UGA': 'Stop', 'UGG': 'Trp',
        'CUU': 'Leu', 'CUC': 'Leu',
        'CUA': 'Leu', 'CUG': 'Leu',
        'CCU': 'Pro', 'CCC': 'Pro',
        'CCA': 'Pro', 'CCG': 'Pro',
        'CAU': 'His', 'CAC': 'His',
        'CAA': 'Gln', 'CAG': 'Gln',
        'CGU': 'Arg', 'CGC': 'Arg',
        'CGA': 'Arg', 'CGG': 'Arg',
        'AUU': 'Ile', 'AUC': 'Ile',
        'AUA': 'Ile', 'AUG': 'Met',
        'ACU': 'Thr', 'ACC': 'Thr',
        'ACA': 'Thr', 'ACG': 'Thr',
        'AAU': 'Asn', 'AAC': 'Asn',
        'AAA': 'Lys', 'AAG': 'Lys',
        'AGU': 'Ser', 'AGC': 'Ser',
        'AGA': 'Arg', 'AGG': 'Arg',
        'GUU': 'Val', 'GUC': 'Val',
        'GUA': 'Val', 'GUG': 'Val',
        'GCU': 'Ala', 'GCC': 'Ala',
        'GCA': 'Ala', 'GCG': 'Ala',
        'GAU': 'Asp', 'GAC': 'Asp',
        'GAA': 'Glu', 'GAG': 'Glu',
        'GGU': 'Gly', 'GGC': 'Gly',
        'GGA': 'Gly', 'GGG': 'Gly'
    }

    protein = []

    for i in range(0, len(mrna) - 2, 3):
        codon = mrna[i:i+3]
        amino_acid = genetic_code[codon]

        if amino_acid == 'Stop':
            break

        protein.append(amino_acid)

    return protein

dna = "TACACCGGTCGCTATT"

mrna = transcribe(dna)
protein = translate(mrna)

print("Original DNA Strand:", dna)
print("Transcribed mRNA:", mrna)
print("Translated Protein:", " -> ".join(protein))
