import csv
from sys import argv

from filter import filter

ram = []

if len(argv) != 2:
    print("Error: Inavlid Number of Arguments")
    print("Usage: ./progam /path/to/ram_export.csv")

with open(argv[1], newline='') as ramfile:

    spamreader = csv.reader(ramfile)

    for row in spamreader:
        if row == ['Address', 'Value', 'PreviousValue', 'InitialValue']:
            continue
        ram.append(row)

with open("output.csv", "w", newline='') as outputFile:
    output = csv.writer(outputFile, quoting=csv.QUOTE_MINIMAL)

    output.writerow(['Address', 'Value', 'PreviousValue', 'InitialValue'])

    for address in ram:
        if filter(int(address[0], 16),
                  int(address[1], 16),
                  int(address[2], 16),
                  int(address[3], 16)):
            output.writerow(address)
