import sys

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python swap_numbers.py <a> <b>")
    else:
        a = int(sys.argv[1])
        b = int(sys.argv[2])

        print(f"Before Swap: a = {a}, b = {b}")

        # Swap using temp variable
        temp = a
        a = b
        b = temp

        print(f"After Swap: a = {a}, b = {b}")
