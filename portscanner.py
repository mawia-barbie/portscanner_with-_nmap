# nmap_scanner.py
import nmap

# User input
target =input("Enter target IP or hostname: ") 
ports = input("Enter port range (e.g. 1-1024): ")
args = input("Enter Nmap arguments (e.g. -sV -O): ")


# Initialize Nmap scanner
#Portscanner() is the main class in the nmap module that provides methods for scanning hosts and ports. It allows you to perform various types of scans, including service/version detection, OS detection, and more.
nm = nmap.PortScanner()

print(f"\nScanning {target} on ports {ports}...\n")

# Scan with service/version detection 
nm.scan(target, ports, args)

# Process results and loops through the hosts and protocols to display open ports and their services
for host in nm.all_hosts():
    print(f"Host: {host}")
    print(f"State: {nm[host].state()}")#state() method returns the state of the host (e.g., "up" or "down"). This is useful for determining if the host is responsive before checking for open ports.

    for proto in nm[host].all_protocols():
        print(f"\nProtocol: {proto}")

        ports = nm[host][proto].keys() #keys() method returns a list of all the ports that were scanned for the given protocol. This allows you to iterate through the open ports and retrieve information about each one.
        for port in sorted(ports):#sorts ports in ascending order for better readability.
            service = nm[host][proto][port]['name'] #name key in the dictionary provides the name of the service running on that port (e.g., "http", "ssh", etc.). This is useful for identifying what service is associated with each open port.
            version = nm[host][proto][port]['version']#version key in the dictionary provides the version information of the service running on that port (e.g., "Apache 2.4.41"). This can help identify potential vulnerabilities associated with specific versions of services.
            print(f"[OPEN] Port {port} → {service} {version}")
        