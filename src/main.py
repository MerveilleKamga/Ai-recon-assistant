from recon.whois_lookup import get_whois
from recon.dns_lookup import get_dns_records
from recon.port_scan import scan_ports

domain = input("Enter domain: ")

print("\n=== WHOIS ===")
print(get_whois(domain))

print("\n=== DNS ===")
print(get_dns_records(domain))

print("\n=== PORT SCAN ===")
print(scan_ports(domain))
