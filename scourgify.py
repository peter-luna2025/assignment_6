import sys
import csv

# Validate number of arguments
if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

input_file = sys.argv[1]
output_file = sys.argv[2]

# Ensure both files end with .csv
if not input_file.endswith(".csv") or not output_file.endswith(".csv"):
    sys.exit("Both arguments must be CSV files")

try:
    with open(input_file, newline="") as infile:
        reader = csv.reader(infile)
        rows = list(reader)
except FileNotFoundError:
    sys.exit(f"Input file '{input_file}' does not exist")

# Write transformed CSV with header
with open(output_file, "w", newline="") as outfile:
    writer = csv.writer(outfile)

    # Write header
    writer.writerow(["name", "house"])

    # Process rows (skip header if present)
    for name, house in rows[1:]:  # skip first row of input
        try:
            last, first = [part.strip() for part in name.split(",")]
        except ValueError:
            continue  # skip malformed rows

        new_name = f"{first} {last}"
        writer.writerow([new_name, house])

print(f"Wrote transformed data to {output_file}")
