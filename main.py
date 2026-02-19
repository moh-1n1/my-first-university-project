import requests
from bs4 import BeautifulSoup
import socket
from tabulate import tabulate
import re

def get_subdomains(domain):
    """Scrape crt.sh for subdomains and filter only valid ones."""
    url = f"https://crt.sh/?q={domain}"
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')

        subdomains = set()
        for link in soup.find_all('td'):
            text = link.text.strip()
            if domain in text and not any(x in text for x in ["crt.sh ID", "Logged At", "Issuer Name", "Not Before", "Not After"]):
                subdomains.update(text.split("\n"))  # Split multi-line text

        return {sub.strip() for sub in subdomains if sub.strip()}

    except requests.exceptions.RequestException:
        print("[-] Failed to connect to crt.sh")
        return set()

def check_subdomain_live(subdomain):
    """Check if the subdomain is live by sending an HTTP request."""
    url = f"http://{subdomain}"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return True
    except requests.exceptions.RequestException:
        return False
    return False

def resolve_ip(subdomain):
    """Resolve the subdomain to an IP address using socket."""
    try:
        return socket.gethostbyname(subdomain)
    except socket.gaierror:
        return "N/A"

def main():
    domain = input("Enter the target domain (example.com): ").strip()
    print("\n[+] Fetching subdomains from crt.sh...\n")
    
    subdomains = get_subdomains(domain)
    
    if not subdomains:
        print("[-] No subdomains found.")
        return
    
    print(f"[+] Found {len(subdomains)} possible subdomains.\n")
    
    results = []
    
    for subdomain in subdomains:
        live = check_subdomain_live(subdomain)
        ip = resolve_ip(subdomain) if live else "N/A"
        status = "✔ LIVE" if live else "✘ DEAD"
        
        results.append([subdomain, ip, status])

    print(tabulate(results, headers=["Subdomain", "IP Address", "Status"], tablefmt="grid"))

if __name__ == "__main__":
    main()
