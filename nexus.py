import socket
import urllib.request
import ssl
import os
from datetime import datetime

GREEN = "\033[92m"
CYAN = "\033[96m"
RED = "\033[91m"
RESET = "\033[0m"

def banner():
    os.system("clear")
    print(GREEN + """
╔════════════════════════════════════╗
║      NEXUS CYBER COMMAND CENTER    ║
║         ETHICAL SECURITY LAB       ║
╚════════════════════════════════════╝
""" + RESET)

def password_test():
    password = input("Enter password to test: ")
    score = 0

    if len(password) >= 12:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(not c.isalnum() for c in password):
        score += 1

    print(f"Password score: {score}/5")

def website_check():
    site = input("Enter website URL: ")

    if not site.startswith("https://"):
        site = "https://" + site

    try:
        context = ssl.create_default_context()
        with urllib.request.urlopen(site, context=context, timeout=10) as response:
            print("Status:", response.status)
            print("HTTPS connection successful")
            print("Security headers:", response.headers)
    except Exception as e:
        print(RED + "Connection failed:", e, RESET)

def port_check():
    host = input("Enter your own host/IP: ")
    ports = [21, 22, 25, 53, 80, 443, 8080]

    print("Checking common ports...")
    for port in ports:
        try:
            s = socket.socket()
            s.settimeout(0.5)
            result = s.connect_ex((host, port))
            s.close()

            if result == 0:
                print(GREEN + f"Port {port} OPEN" + RESET)
            else:
                print(f"Port {port} CLOSED")
        except Exception:
            print("Check failed")

def report():
    with open("nexus_report.txt", "w") as f:
        f.write("NEXUS Cyber Security Report\n")
        f.write(str(datetime.now()))
        f.write("\nAuthorized Security Lab\n")

    print("Report created: nexus_report.txt")

def menu():
    while True:
        banner()
        print("""
1. Password Strength Tester
2. Website HTTPS Checker
3. Authorized Port Scanner
4. Generate Security Report
5. Exit
""")

        choice = input("Select option: ")

        if choice == "1":
            password_test()
        elif choice == "2":
            website_check()
        elif choice == "3":
            port_check()
        elif choice == "4":
            report()
        elif choice == "5":
            break
        else:
            print("Invalid choice")

        input("\nPress Enter to continue...")

menu()
