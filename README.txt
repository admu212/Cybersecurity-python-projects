SOC TOOLKIT v2.0
Author: ~Adam Mujittaba
Purpose: Basic SOC triage tool built in Python
FEATURES
1. Find My IP + Check if Computer is Online
   - Shows hostname and local IP
   - Validates IP input before pinging
   - Reports ONLINE / OFFLINE

2. Scan Ports of a Computer
   - Validates IP input before scanning
   - Checks FTP, SSH, HTTP, HTTPS, SMB, RDP, MySQL, HTTP-Proxy
   - Warns HIGH RISK if FTP, SMB, RDP, or MySQL is exposed

3. Analyze Logs - Catch Attacker
   - Reads security.log in same folder as program
   - Counts failed logins per IP
   - Flags IP with 5 or more failures as ATTACK
   - Sorted worst first, with summary

HOW TO RUN
- Python: python soc_toolkit.py
- Windows: double-click soc_toolkit.exe
- Keep security.log in same folder as exe for Option 3

TESTED
- Invalid IP rejected: hello, 999.999.999.999
- Online check: 8.8.8.8, 127.0.0.1
- Offline check: 192.168.99.99
- Port scan: 127.0.0.1, SMB 445 warning confirmed
- Log analysis: 192.168.1.50 flagged
