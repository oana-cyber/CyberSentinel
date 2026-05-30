
import hashlib
import os
import json

def calculate_hash(filepath, hash_algorithm='sha256'):
    """Calculates the hash of a file using the specified algorithm."""
    hasher = hashlib.new(hash_algorithm)
    with open(filepath, 'rb') as f:
        while True:
            chunk = f.read(4096)
            if not chunk:
                break
            hasher.update(chunk)
    return hasher.hexdigest()

def create_baseline(directory, hash_algorithm='sha256', output_file='baseline.json'):
    """Creates a baseline of file hashes for a given directory."""
    baseline = {}
    for root, _, files in os.walk(directory):
        for filename in files:
            filepath = os.path.join(root, filename)
            try:
                baseline[filepath] = calculate_hash(filepath, hash_algorithm)
            except Exception as e:
                print(f"Error processing {filepath}: {e}")
    with open(output_file, 'w') as f:
        json.dump(baseline, f, indent=4)
    print(f"Baseline created and saved to {output_file}")
    return baseline

def check_integrity(directory, baseline_file='baseline.json', hash_algorithm='sha256'):
    """Checks the integrity of files against a previously created baseline."""
    if not os.path.exists(baseline_file):
        print(f"Error: Baseline file '{baseline_file}' not found. Please create a baseline first.")
        return

    with open(baseline_file, 'r') as f:
        baseline = json.load(f)

    current_state = {}
    for root, _, files in os.walk(directory):
        for filename in files:
            filepath = os.path.join(root, filename)
            try:
                current_state[filepath] = calculate_hash(filepath, hash_algorithm)
            except Exception as e:
                print(f"Error processing {filepath}: {e}")

    print("\n--- Integrity Check Results ---")
    modified_files = []
    new_files = []
    deleted_files = []

    # Check for modified and deleted files
    for filepath, baseline_hash in baseline.items():
        if filepath not in current_state:
            deleted_files.append(filepath)
        elif current_state[filepath] != baseline_hash:
            modified_files.append(filepath)

    # Check for new files
    for filepath in current_state:
        if filepath not in baseline:
            new_files.append(filepath)

    if not modified_files and not new_files and not deleted_files:
        print("All files are intact. No changes detected.")
    else:
        if modified_files:
            print("\nModified Files:")
            for f in modified_files:
                print(f"  - {f}")
        if new_files:
            print("\nNew Files:")
            for f in new_files:
                print(f"  - {f}")
        if deleted_files:
            print("\nDeleted Files:")
            for f in deleted_files:
                print(f"  - {f}")

    print("-------------------------------")

if __name__ == "__main__":
    target_directory = input("Enter the directory to monitor (e.g., . for current directory): ")
    if not os.path.isdir(target_directory):
        print("Invalid directory. Exiting.")
    else:
        print("\nChoose an action:")
        print("1. Create Baseline")
        print("2. Check Integrity")
        choice = input("Enter your choice (1 or 2): ")

        if choice == '1':
            create_baseline(target_directory)
        elif choice == '2':
            check_integrity(target_directory)
        else:
            print("Invalid choice. Exiting.")
