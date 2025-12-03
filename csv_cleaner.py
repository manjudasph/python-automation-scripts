import csv

def clean_csv(input_file, output_file):
    with open(input_file, "r") as infile, open(output_file, "w", newline="") as outfile:
        reader = csv.reader(infile)
        writer = csv.writer(outfile)

        cleaned_count = 0
        for row in reader:
            if any(row):  # Skip empty rows
                writer.writerow(row)
                cleaned_count += 1

        print(f"Cleaned CSV saved as: {output_file}")
        print(f"Rows saved: {cleaned_count}")

if __name__ == "__main__":
    inp = input("Enter input CSV: ")
    out = input("Enter output CSV: ")
    clean_csv(inp, out)
