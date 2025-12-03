import os

def bulk_rename(folder_path, prefix):
    files = os.listdir(folder_path)
    for count, filename in enumerate(files, start=1):
        old_path = os.path.join(folder_path, filename)
        new_filename = f"{prefix}_{count}{os.path.splitext(filename)[1]}"
        new_path = os.path.join(folder_path, new_filename)
        os.rename(old_path, new_path)
        print(f"Renamed: {filename} -> {new_filename}")

if __name__ == "__main__":
    path = input("Enter folder path: ")
    prefix = input("Enter prefix: ")
    bulk_rename(path, prefix)
