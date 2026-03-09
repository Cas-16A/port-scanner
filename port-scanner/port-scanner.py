import socket
from concurrent.futures import ThreadPoolExecutor
import sys

def scan_port(target, port):
    """Scan a single port on the target IP."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))

        if result == 0:
            try:
                banner = sock.recv(1024).decode().strip()
            except:
                banner = "Unknown service"
            print(f"[OPEN] Port {port} | Service: {banner}")

        sock.close()
    except Exception:
        pass

def main():
    if len(sys.argv) < 2:
        print("Usage: python port_scanner.py <target_ip>")
        sys.exit(1)

    target = sys.argv[1]
    ports = range(20, 1025)  # common ports

    print(f"\nScanning {target}...\n")
    with ThreadPoolExecutor(max_workers=100) as executor:
        executor.map(lambda p: scan_port(target, p), ports)

    print("\nScan finished.")

if __name__ == "__main__":
    main()