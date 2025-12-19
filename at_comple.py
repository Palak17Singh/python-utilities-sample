def at_comple(seq):
    """
    Calculates AT content (%) and returns the complementary DNA sequence.

    Parameters:
        seq (str): DNA sequence containing only A, T, G, C characters

    Returns:
        dict: {
            'length': int,
            'at_content': float,
            'complement_sequence': str
        }

    Raises:
        ValueError: If the sequence is empty or contains invalid characters
    """

    if not seq:
        raise ValueError("Empty sequence provided")

    seq = seq.upper()

    valid_bases = {"A", "T", "G", "C"}
    if any(base not in valid_bases for base in seq):
        raise ValueError("Invalid character found in sequence")

    length = len(seq)

    at_count = seq.count("A") + seq.count("T")
    at_percentage = round((at_count / length) * 100, 2)

    complement_map = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G"
    }

    complement_sequence = "".join(complement_map[base] for base in seq)

    return {
        "length": length,
        "at_content": at_percentage,
        "complement_sequence": complement_sequence
    }


if __name__ == "__main__":
    sample_sequence = "ATGCGTAA"
    result = at_comple(sample_sequence)
    print(result)
