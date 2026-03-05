import subprocess
import json

def scan_tools():
    tools = {}
    
    # Check Python version
    try:
        result = subprocess.run(["python", "--version"], capture_output=True, text=True)
        tools["python"] = {
            "version": result.stdout.strip(),
            "path": find_executable("python")
        }
    except Exception as e:
        print(f"Error checking Python: {e}")
    
    # Check Node.js version
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True)
        tools["node"] = {
            "version": result.stdout.strip(),
            "path": find_executable("node")
        }
    except Exception as e:
        print(f"Error checking Node.js: {e}")
    
    # Check Git version
    try:
        result = subprocess.run(["git", "--version"], capture_output=True, text=True)
        tools["git"] = {
            "version": result.stdout.strip(),
            "path": find_executable("git")
        }
    except Exception as e:
        print(f"Error checking Git: {e}")
    
    return tools

def find_executable(name):
    try:
        result = subprocess.run(["where", name], capture_output=True, text=True)
        if result.returncode == 0:
            return result.stdout.strip().split('\n')[0]
        return None
    except Exception:
        return None