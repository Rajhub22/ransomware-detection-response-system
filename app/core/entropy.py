
"""Calculate Shannon entropy for file data."""

import math
from collections import Counter
from pathlib import Path


def calculate_entropy(data: bytes) -> float:
    """Return Shannon entropy in bits per byte, from 0 to 8."""
    if not data:
        return 0.0

    total = len(data)
    frequencies = Counter(data)

    entropy = 0.0
    for count in frequencies.values():
        probability = count / total
        entropy -= probability * math.log2(probability)

    return entropy


def file_entropy(
    file_path: str | Path,
    sample_size: int = 65536,
) -> float:
    """Calculate entropy from the first sample_size bytes of a file."""
    if sample_size <= 0:
        raise ValueError("sample_size must be greater than zero.")

    path = Path(file_path)

    with path.open("rb") as file:
        sample = file.read(sample_size)

    return calculate_entropy(sample)
