import sys
import csv
from tabulate import tabulate

# --- Validate CLI input ---
if len(sys.argv) < 2:
    print("Usage: python pizza.py <filename.csv>")
    sys.exit(1)

filename = sys.argv[1]

# --- Read the CSV file ---
try:
    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        # Detect the first column name dynamically
        column_names = reader.fieldnames
        if not column_names:
            print("Error: CSV file has no header row.")
            sys.exit(1)

        pizza_column = column_names[0]   # first column is the pizza name
        headers = ["Name", "Small", "Large"]

        table = []
        for row in reader:
            table.append([
                row[pizza_column],
                row["Small"],
                row["Large"]
            ])

except FileNotFoundError: