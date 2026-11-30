
"""Tests for the RDRS entropy detector."""

import random

from app.core.entropy import calculate_entropy


def test_empty_data_has_zero_entropy():
    assert calculate_entropy(b"") == 0.0


def test_repeated_bytes_have_zero_entropy():
    assert calculate_entropy(b"A" * 1000) == 0.0


def test_balanced_binary_data_has_one_bit_entropy():
    data = b"\x00\x01" * 500
    assert calculate_entropy(data) == 1.0


def test_random_bytes_have_high_entropy():
    generator = random.Random(42)
    data = bytes(generator.randrange(256) for _ in range(10000))

    assert calculate_entropy(data) > 7.8
