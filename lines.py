import sys

# Validate number of arguments
if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

filename = sys.argv[1]

# Optional: ensure it's a .py file
if not filename.endswith(".py"):
    sys.exit("Not a Python file")


def file_len(fname):
    try:
        with open(fname) as f:
            count = 0
            for count, _ in enumerate(f, start=1):
                pass
            return count
    except FileNotFoundError:
        sys.exit("File does not exist")


print(file_len(filename))
