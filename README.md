# File Integrity Monitor

This program hashes every file in a folder(SHA-256). These get saved as a baseline and later reports changed, added, and deleted files from the baseline. This allows users to verify the integrity of files in a folder.


## How to run

```
python3 monitor.py baseline <folder> <baseline_file>
python3 monitor.py check <folder> <baseline_file>
python3 -m pytest
```

## Example output

```
python3 monitor.py baseline test_folder baseline_test_folder
Baseline saved: 2 files.

python3 monitor.py check test_folder baseline_test_folder
No changes

```

## Limitations
- This program doesn't protect the baseline file w/ encryption, signature, etc.
- This program doesn't factor in file permissions
- It says which file changed, but not who changed it or when
