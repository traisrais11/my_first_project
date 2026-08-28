import os
import shutil
import hashlib
import json
from datetime import datetime

class DevToolbox:
    """A collection of lightweight developer utility tools."""

    @staticmethod
    def organize_files(directory_path):
        """Organize files in a directory by their file extensions."""
        if not os.path.exists(directory_path):
            return {"status": "error", "message": "Directory not found"}
        
        file_counts = {}
        for filename in os.listdir(directory_path):
            file_path = os.path.join(directory_path, filename)
            if os.path.isfile(file_path):
                ext = filename.split('.')[-1].lower() if '.' in filename else 'others'
                target_folder = os.path.join(directory_path, f"{ext}_files")
                os.makedirs(target_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(target_folder, filename))
                file_counts[ext] = file_counts.get(ext, 0) + 1
        
        return {"status": "success", "organized_files": file_counts}

    @staticmethod
    def generate_file_hash(file_path, algorithm="sha256"):
        """Generate a cryptographic hash for any given file."""
        if not os.path.isfile(file_path):
            return {"status": "error", "message": "File not found"}
        
        hasher = getattr(hashlib, algorithm)()
        with open(file_path, "rb") as f:
            while chunk := f.read(4096):
                hasher.update(chunk)
        
        return {
            "status": "success",
            "file": os.path.basename(file_path),
            "algorithm": algorithm,
            "hash": hasher.hexdigest()
        }

    @staticmethod
    def json_formatter(raw_json_str):
        """Validate and format a raw JSON string with indentation."""
        try:
            parsed = json.loads(raw_json_str)
            formatted = json.dumps(parsed, indent=4)
            return {"status": "success", "formatted_json": formatted}
        except json.JSONDecodeError as e:
            return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    print("DevToolbox v1.0.0 - Modular Developer Utilities")
    print(f"Session initialized at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
