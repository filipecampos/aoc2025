def main(filename):
    dial = 50

    # "method 0x434C49434B" means you're actually supposed to count the number of times any click
    # causes the dial to point at 0, regardless of whether it happens during a rotation or at the
    # end of one.
    password = 0

    with open(filename, 'r') as f:
        for line in f:
            rotation = line.strip()
            value = int(rotation[1:])
            old_dial = dial
            if rotation[0] == "L":
                # Moving left (decreasing)
                for i in range(1, value + 1):
                    pos = (old_dial - i) % 100
                    if pos == 0:
                        password += 1
                dial = (old_dial - value) % 100
            elif rotation[0] == "R":
                # Moving right (increasing)
                for i in range(1, value + 1):
                    pos = (old_dial + i) % 100
                    if pos == 0:
                        password += 1
                dial = (old_dial + value) % 100
            print(f"Dial is now at: {dial} after rotation {rotation[0]} {rotation[1:]}")
    print(f"The password is: {password}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day1_2.py <filename>")
    else:
        main(sys.argv[1])
