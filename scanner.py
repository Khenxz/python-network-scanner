import socket
import ipaddress
import os
from concurrent.futures import ThreadPoolExecutor

#imput network

network= input("Enter the network address(example 192.168.1.0/24 or google.com): ")
try:
    network_obj = ipaddress.IPv4Network(network, strict=False)
except:
    try:
        ip = socket.gethostbyname(network)
        network_obj = ipaddress.IPv4Network(ip + "/32", strict=False)
        print(f"Resolved {network} -> {ip}")
    except:
        print("Invalid network or hostname.")
        exit()

print(f'\nStarting scan on network: {network}')
print('-' * 40)

#ping sweep

def is_host_up(ip):

    response = os.system(f"ping -n 1 -w 50 {ip} > nul")
    
    if response == 0:
        print(f"{ip} is up.")
        return True
    
    return False

#grab banner

def grab_banner(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

            s.settimeout(1)
            s.connect((str(ip), port))

            try:
                s.send(b"\n")
            except:
                pass


            banner = s.recv(1024).decode(errors="ignore").strip()

            return banner
    except:
        return ""    

#detect http service

def grab_http_server(ip, port):
   
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

            s.settimeout(1)
            s.connect((str(ip), port))

            request = f"HEAD / HTTP/1.1\r\nHost: {ip}\r\n\r\n"

            s.send(request.encode())

            response = s.recv(1024).decode(errors="ignore")

            for line in response.split("\n"):

                if "Server:" in line:
                    return line.strip()
            return ""
    except:
        return ""
#scan ports

open_ports_count=0

def scan_port(ip,port):
    global open_ports_count

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            
            if s.connect_ex((str(ip), port)) == 0:

                open_ports_count += 1

                try:
                    service = socket.getservbyport(port)
                except:
                    service = "Unknown"

                banner= "" 
                
                #detect server http
                if port in [80,443,8080,8000,8443]:
                    banner = grab_http_server(ip, port)
                else:
                    
                    banner = grab_banner(ip, port)


                if banner:
                    print(f"{ip} -> Port {port} is open ({service}) |  {banner}")
                else:
   
                    print(f"{ip} -> Port {port} is open ({service})")
    except:
        pass

#scan host
def scan_host(ip):
    print(f"\nHost {ip}...")

    with ThreadPoolExecutor(max_workers=100) as executor:
        for port in range(1, 1025):
            executor.submit(scan_port, ip, port)

#ping sweep multithreaded        

active_hosts = []

if network_obj.prefixlen == 32:
    hosts = [network_obj.network_address]
else:
    hosts = list(network_obj.hosts())


with ThreadPoolExecutor(max_workers=100) as executor:
    results = executor.map(is_host_up, hosts)

for ip,status in zip(hosts, results):
        if status:
            active_hosts.append(ip)

#scan ports  with threads
with ThreadPoolExecutor(max_workers=50) as executor:
    for ip in active_hosts:
        executor.submit(scan_host, ip)

print('-' * 40)
print("Scan completed.")

print(f'Hosts discovered: {len(active_hosts)}')
print(f'Open ports found: {open_ports_count}')
print('-' * 40)
      