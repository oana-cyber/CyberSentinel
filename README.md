# CyberSentinel: A Learning Lab for Security Essentials

## Project: File Integrity Monitor

This project demonstrates a fundamental cybersecurity concept: **File Integrity Monitoring (FIM)**. It's a Python-based tool designed to detect unauthorized changes to files within a specified directory by comparing their current cryptographic hashes against a previously established baseline.

## Why is File Integrity Monitoring Important?

In cybersecurity, maintaining the integrity of files is paramount. Malicious actors often attempt to modify system files, configuration files, or data files to:

*   **Install malware:** Replacing legitimate executables with malicious ones.
*   **Escalate privileges:** Modifying configuration files to gain higher access.
*   **Exfiltrate data:** Tampering with logs to cover their tracks or altering data before exfiltration.
*   **Deface websites:** Changing web content for malicious purposes.

By monitoring file integrity, organizations can quickly detect such unauthorized changes, enabling rapid response and mitigation of potential threats.

## How it Works

The `file_integrity_monitor.py` script performs two primary functions:

1.  **Create Baseline (`create_baseline` function):**
    *   It traverses a specified directory and calculates the cryptographic hash (using SHA256 by default) for each file.
    *   These hashes, along with their corresponding file paths, are stored in a `baseline.json` file.
    *   This baseline serves as a 
 "known good" state for future comparisons.

2.  **Check Integrity (`check_integrity` function):**
    *   It recalculates the hashes of all files in the monitored directory.
    *   It then compares these new hashes against the ones stored in the `baseline.json`.
    *   Any discrepancies (modified, new, or deleted files) are reported, indicating potential security incidents or unauthorized alterations.

## Technical Details

*   **Hashing Algorithm:** Uses `hashlib` to implement SHA256 (Secure Hash Algorithm 256). SHA256 is a cryptographic hash function that produces a 256-bit (32-byte) hash value. A small change in the input file will result in a drastically different hash value, making it suitable for integrity checks.
*   **File System Traversal:** Employs `os.walk` to efficiently traverse the directory structure and access all files.
*   **JSON for Baseline:** Stores the baseline data in a human-readable and easily parsable JSON format.

## How to Run

1.  **Save the script:** Save the provided Python code as `file_integrity_monitor.py`.
2.  **Run from terminal:** Open your terminal or command prompt, navigate to the directory where you saved the script, and run:
    ```bash
    python3 file_integrity_monitor.py
    ```
3.  **Follow prompts:** The script will ask you to enter the directory you wish to monitor (e.g., `.` for the current directory) and then choose whether to `Create Baseline` or `Check Integrity`.

### Example Usage:

**To create a baseline:**

```bash
python3 file_integrity_monitor.py
Enter the directory to monitor (e.g., . for current directory): .
Choose an action:
1. Create Baseline
2. Check Integrity
Enter your choice (1 or 2): 1
Baseline created and saved to baseline.json
```

**To check integrity after some changes (e.g., creating a new file, modifying an existing one):**

```bash
python3 file_integrity_monitor.py
Enter the directory to monitor (e.g., . for current directory): .
Choose an action:
1. Create Baseline
2. Check Integrity
Enter your choice (1 or 2): 2

--- Integrity Check Results ---

New Files:
  - ./new_document.txt
Modified Files:
  - ./important_file.txt
-------------------------------
```

## Learning and Future Enhancements

This project serves as an excellent starting point for understanding file integrity. Potential enhancements and learning opportunities include:

*   **Real-time Monitoring:** Implement a system that continuously monitors for changes rather than requiring manual checks.
*   **Event Logging:** Log integrity check results to a secure log file with timestamps.
*   **Alerting:** Integrate with notification systems (email, SMS) to alert administrators of detected changes.
*   **Exclusion Lists:** Allow users to specify files or directories to exclude from monitoring.
*   **GUI Development:** Create a graphical user interface for easier interaction.
*   **Cloud Integration:** Extend to monitor files in cloud storage solutions.

This project showcases a foundational understanding of Python programming, file system interaction, cryptographic hashing, and a practical application in cybersecurity. It demonstrates a proactive approach to learning and applying security principles.

## Author

Manus AI
