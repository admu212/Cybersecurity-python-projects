import socket
import subprocess
import ipaddress

print("===================================")
print("   SOC TOOLKIT v2.0")
print("===================================")

while True:
    print("\n--- MENU ---")
    print("1. Find My IP + Check if Computer is Online")
    print("2. Scan Ports of a Computer")
    print("3. Analyze Logs - Catch Attacker")
    print("4. Exit")
    
    choice = input("Choose 1, 2, 3 or 4: ").strip()

    # OPTION 1 - PROJECT 1 (FIXED WITH PING)
    if choice == "1":
        my_name = socket.gethostname()
        my_ip = socket.gethostbyname(my_name)
        print(f"\nMy Computer: {my_name}")
        print(f"My IP: {my_ip}")
        target = input("Enter IP to check: ").strip()
        try:
            ipaddress.ip_address(target)
        except ValueError:
            print("[-] Invalid IP address. Example: 8.8.8.8")
            continue
        print(f"Pinging {target}...")
        result = subprocess.run(
            ["ping", "-n", "3", "-w", "2000", target],
            stdout=subprocess.DEVNULL
        )
        if result.returncode == 0:
            print(f"[+] {target} is ONLINE")
        else:
            print(f"[-] {target} is OFFLINE or BLOCKED")

    # OPTION 2 - PROJECT 2
    elif choice == "2":
        target = input("Enter IP to scan: ").strip()
        try:
            ipaddress.ip_address(target)
        except ValueError:
            print("[-] Invalid IP address. Example: 8.8.8.8")
            continue
        print(f"\nScanning {target}...")
        ports = {
            21: "FTP",
            22: "SSH",
            80: "HTTP",
            443: "HTTPS",
            445: "SMB - File Sharing",
            3389: "RDP - Remote Desktop",
            3306: "MySQL Database",
            8080: "HTTP-Proxy"
        }
        for port, service in ports.items():
            try:
                s = socket.socket()
                s.settimeout(1)
                s.connect((target, port))
                print(f"[+] Port {port} ({service}) is OPEN")
                if port in [21,445, 3389, 3306]:
                    print(f"    [!] WARNING: {service} exposed")
                s.close()
            except:
                print(f"[-] Port {port} ({service}) is CLOSED")
       # OPTION 3 - PROJECT 3
    elif choice == "3":
        print("\nAnalyzing security.log...")
        failed_count = {}
        try:
            with open("security.log", "r") as file:
                for line in file:
                    if "Failed login" in line:
                        ip = line.split()[-1]
                        if ip in failed_count:
                            failed_count[ip] = failed_count[ip] + 1
                        else:
                            failed_count[ip] = 1

            if not failed_count:
                print("[+] No failed logins found. System clean.")
            else:
                sorted_ips = sorted(failed_count.items(), key=lambda x: x[1], reverse=True)
                for ip, count in sorted_ips:
                    word = "time" if count == 1 else "times"
                    if count >= 5:
                        print(f"[!] ATTACK! IP {ip} failed {count} {word} - BLOCK IT!")
                    else:
                        print(f"[+] OK - IP {ip} failed {count} {word} - Normal")

            attackers = sum(1 for count in failed_count.values() if count >= 5)
            print(f"\nSummary: {len(failed_count)} IP(s) with failed logins, {attackers} attacker(s) detected.")
        except FileNotFoundError:
            print("[-] security.log not found! Make sure it's in same folder.")
