import random


def encode(value):
    # Split integer into two bytes using bitwise operators
    high = value >> 8      # upper byte (bits 8-11)
    low = value & 0xFF     # lower byte (bits 0-7)
    return high, low


def decode(high, low):
    # Reconstruct original integer from two bytes
    value = (high << 8) | low
    return value


# Test loop — 10 random values from 0 to 4095
test_values = random.sample(range(0, 4096), 10)

for original in test_values:
    high, low = encode(original)
    decoded = decode(high, low)

    assert decoded == original  # must always match

    print(f"Original: {original} → High: {high}, Low: {low} → Decoded: {decoded} ✓")
