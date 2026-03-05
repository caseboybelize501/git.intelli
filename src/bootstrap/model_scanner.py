import os
import hashlib

def scan_models(drives):
    models = []
    for drive in drives:
        try:
            for root, dirs, files in os.walk(drive):
                for file in files:
                    if file.endswith(('.pt', '.bin', '.model', '.h5')):
                        path = os.path.join(root, file)
                        sha256 = calculate_sha256(path)
                        models.append({
                            "path": path,
                            "sha256": sha256
                        })
        except Exception as e:
            print(f"Error scanning {drive}: {e}")
    return models

def calculate_sha256(file_path):
    hash_sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_sha256.update(chunk)
        return hash_sha256.hexdigest()
    except Exception:
        return "unknown"