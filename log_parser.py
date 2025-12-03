def extract_errors(log_file):
    with open(log_file, "r") as file:
        lines = file.readlines()

    errors = [line for line in lines if "ERROR" in line or "Error" in line]

    output_file = "errors_only.log"
    with open(output_file, "w") as out:
        out.writelines(errors)

    print(f"Extracted {len(errors)} error lines to {output_file}")

if __name__ == "__main__":
    log_path = input("Enter log file path: ")
    extract_errors(log_path)
