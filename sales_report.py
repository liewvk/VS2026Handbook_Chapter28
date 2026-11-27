
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path

source = Path("sales.csv")

# Create sample CSV file if it does not exist
if not source.exists():
    source.write_text(
        "item,quantity,unit_price\n"
        "Pen,10,1.50\n"
        "Notebook,4,8.00\n",
        encoding="utf-8"
    )

entries = []

# Read and process CSV data
with source.open(newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        try:
            qty = int(row["quantity"])
            price = Decimal(row["unit_price"])

            if qty < 0 or price < 0:
                raise ValueError("Negative value")

            entries.append((row["item"], qty * price))

        except (ValueError, InvalidOperation, KeyError) as exc:
            raise ValueError(f"Invalid row: {row}") from exc

# Calculate total sales
total = sum(
    (value for _, value in entries),
    Decimal("0")
)

# Prepare report
lines = ["SALES REPORT", "------------"]

lines += [
    f"{item}: RM{value:.2f}"
    for item, value in entries
]

lines.append(f"TOTAL: RM{total:.2f}")

# Save report to text file
Path("sales_report.txt").write_text(
    "\n".join(lines),
    encoding="utf-8"
)

# Display report
print("\n".join(lines))
