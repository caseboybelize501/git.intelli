import os
import hashlib
import subprocess
import json
from src.bootstrap.system_profile import write_system_profile
from src.bootstrap.model_scanner import scan_models
from src.bootstrap.tool_scanner import scan_tools
from src.bootstrap.port_registry import scan_ports

def scan_system():
    print("Starting system scan...")
    
    # Walk C:\ D:\ for model files
    models = scan_models(["C:\", "D:\"])
    
    # Probe inference servers
    inference_servers = probe_inference_servers()
    
    # Inventory python3/node/git
    tools = scan_tools()
    
    # Check active ports
    ports = scan_ports()
    
    # Write system profile
    profile = {
        "models": models,
        "inference_servers": inference_servers,
        "tools": tools,
        "ports": ports
    }
    write_system_profile(profile)
    print("System scan complete.")
    return profile

def probe_inference_servers():
    # Placeholder for probing inference servers
    return ["http://localhost:8080"]