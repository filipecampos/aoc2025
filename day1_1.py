def main(filename):
    dial = 50

    # The actual password is the number of times the dial is left pointing at 0 after any rotation in the sequence.
    password = 0

    with open(filename, 'r') as f:
        for line in f:
            rotation = line.strip()
            if rotation[0] == "L":
                dial -= int(rotation[1:])
            elif rotation[0] == "R":
                dial += int(rotation[1:])

            dial %= 100  # Wrap around the dial (0-99)
            print(f"Dial is now at: {dial} after rotation {rotation[0]} {rotation[1:]}")
            if dial == 0:
                password += 1
                print("Dial hit 0!")
    print(f"The password is: {password}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day1_1.py <filename>")
    else:
        main(sys.argv[1])
