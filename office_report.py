import csv
from pathlib import Path
file = Path('sales_input.csv')
with file.open('w', newline='', encoding='utf-8') as stream:
    writer = csv.writer(stream)
    writer.writerows([['employee', 'amount'], ['Aina', 240], ['Ben', 310], ['Aina', 125]])
totals = {}
with file.open(newline='', encoding='utf-8') as stream:
    for row in csv.DictReader(stream):
        totals[row['employee']] = totals.get(row['employee'], 0) + int(row['amount'])
for name, total in sorted(totals.items()):
    print(f'{name}: RM{total:.2f}')

