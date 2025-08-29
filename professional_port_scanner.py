# Professional Port Scanner
# Automatically detects local IP
# Scans a range of ports
# Shows open ports and common service names
# Visualizes open vs closed ports with a bar chart

import socket
import matplotlib.pyplot as plt
import numpy as np


# Auto-detect local IP

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Doesn't actually connect, just used to get IP
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip


# Common services for ports

common_services = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3389: "RDP",
}


# Port Scanner

def scan_ports(target_ip, port_range):
    open_ports = []
    closed_ports = []
    for port in port_range:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target_ip, port))
        if result == 0:
            open_ports.append(port)
            print(f"Port {port} ({common_services.get(port,'Unknown')}) is OPEN")
        else:
            closed_ports.append(port)
        sock.close()
    return open_ports, closed_ports


# Plot Results

def plot_ports(open_ports, closed_ports, port_range):
    status = ["Open" if port in open_ports else "Closed" for port in port_range]
    colors = ['green' if s=="Open" else 'red' for s in status]

    plt.figure(figsize=(12,3))
    plt.bar(port_range, [1]*len(port_range), color=colors)
    plt.xticks(port_range)
    plt.yticks([])
    plt.xlabel("Port Number")
    plt.title("Port Scanner Results (Green=Open, Red=Closed)")
    plt.show()


# Main

if __name__ == "__main__":
    target = get_local_ip()
    print(f"Scanning local IP: {target}")

    start_port = int(input("Enter start port (e.g., 20): "))
    end_port = int(input("Enter end port (e.g., 1024): "))
    port_range = range(start_port, end_port+1)

    open_ports, closed_ports = scan_ports(target, port_range)
    print(f"\nOpen ports: {open_ports}")
    print(f"Closed ports: {len(closed_ports)} ports")

    plot_ports(open_ports, closed_ports, port_range)
