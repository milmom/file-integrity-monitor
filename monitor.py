import hashlib
import os
import json
import sys

def save_baseline(hashes, path):
  with open(path, "w") as f:
    json.dump(hashes, f)
    return None

def load_baseline(path):
  try:
    with open(path, "r") as f:
      data = json.load(f)
    return data
  except FileNotFoundError:
    print("Error: Baseline file not found.")
    return
  

def scan_folder(folder):
  file_to_hash = {}
  for root, dirs, files in os.walk(folder):
    for name in files:
      current_root = os.path.join(root, name)
      current_hash = hash_file(current_root)
      file_to_hash[current_root] = current_hash
  return file_to_hash


def hash_file(path):
  with open(path, "rb") as f:
    file_bytes = f.read()
    file_hash = hashlib.sha256(file_bytes).hexdigest()
    return file_hash

def compare(old, new):
  status = {'changed': [], 'added': [], 'deleted': []}
  for path in new:
    if path in new and path in old and old[path] != new[path]:
      status['changed'].append(path)
    
    if path in new and path not in old:
      status['added'].append(path)

  for path in old:
    if path in old and path not in new:
      status['deleted'].append(path)

  return status

if __name__ == "__main__":        
    
    num = sys.argv
    if len(num) < 4:
        print('Usage: python3 monitor.py baseline <folder> <baseline_file> | python3 monitor.py check <folder> <baseline_file>')
    elif sys.argv[1] == 'baseline':
        if os.path.isdir(sys.argv[2]) == True:
          scan = scan_folder(sys.argv[2])
          save_baseline(scan, sys.argv[3])
          print('Baseline saved:', len(scan), 'files.')
        else:
          print("The folder doesn't exist. Try again with an existing folder.")
         
    elif sys.argv[1] == 'check':
        if os.path.isdir(sys.argv[2]) == True:
            baseline = load_baseline(sys.argv[3])
            if baseline == None:
              print('No baseline exists. Try to load the baseline file again.')
            else:
              fresh_scan = scan_folder(sys.argv[2])
              comparison = compare(baseline, fresh_scan)
              for path in comparison['changed']:
                print('CHANGED:', path)
              for path in comparison['added']:
                print('ADDED:', path)
              for path in comparison['deleted']:
                print('DELETED:', path)
              if comparison['changed'] == [] and comparison['added'] == [] and comparison['deleted'] == []:
                print('No changes')
        else:
            print("The folder doesn't exist. Try again with an existing folder.")
        
            
    else:
      print('ERROR: Bad mode | Usage: python3 monitor.py baseline <folder> <baseline_file> or python3 monitor.py check <folder> <baseline_file>')
          
