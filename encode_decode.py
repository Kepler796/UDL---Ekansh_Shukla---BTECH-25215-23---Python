def encode(value):

    high = value >> 8  # upper byte (bits 8-11)
    low = value & 0xFF  # lower byte (bits 0-7)
    return high, low


def decode(high, low):

    value = (high << 8) | low
    return value


if __name__ == "__main__":

    while True:
        try:
            count = int(input("How many values do you want to test (1-10)? "))
            if 1 <= count <= 10:
                break
            else:
                print("Please enter a number between 1 and 10.")
        except ValueError:
            print("Invalid input. Enter a whole number.")

    test_values = []
    print(f"\nEnter {count} values, each between 0 and 4095:")

    for i in range(count):
        while True:
            try:
                val = int(input(f"  Value {i+1}: "))
                if 0 <= val <= 4095:
                    test_values.append(val)
                    break
                else:
                    print("  Out of range. Enter a value between 0 and 4095.")
            except ValueError:
                print("  Invalid input. Enter a whole number.")

    print("\nResults:")
    for original in test_values:
        high, low = encode(original)
        decoded = decode(high, low)
        assert decoded == original
        print(
            f"  Original: {original} -> High: {high}, Low: {low} -> Decoded: {decoded} OK"
        )
