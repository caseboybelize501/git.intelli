import subprocess

def scan_ports():
    ports = []
    try:
        # Run netstat command to get active listening ports
        result = subprocess.run(["netstat", "-an"], capture_output=True, text=True)
        lines = result.stdout.split('\n')
        
        for line in lines:
            if 'LISTEN' in line and '0.0.0.0:' in line:
                parts = line.split()
                if len(parts) > 1:
                    port = parts[-1].split(':')[1]
                    ports.append(int(port))
    except Exception as e:
        print(f"Error scanning ports: {e}")
    
    return list(set(ports))